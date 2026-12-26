#!/usr/bin/env python3
"""Where past agent sessions lost time. Reads Claude Code and Codex logs on this machine, changes nothing.

usage: history.py [project folder] [--also old-name] [--all] [--days 30] [--top 15]
"""
import argparse, collections, datetime as dt, json, os, re, shutil, statistics, subprocess
from pathlib import Path

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('project', nargs='?', default='.')
ap.add_argument('--all', action='store_true', help='every project, not only this one')
ap.add_argument('--also', action='append', default=[], help='another folder name the project had, repeatable')
ap.add_argument('--days', type=int, default=30)
ap.add_argument('--top', type=int, default=15)
a = ap.parse_args()
home, root = Path.home(), os.path.realpath(a.project)
since = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=a.days)

SECRET = re.compile(r'''(?i)\b(?:sk|pk|rk|ghp|gho|ghs|github_pat|npm|xox[abpr]|glpat|AKIA|AIza)[-_A-Za-z0-9]{8,}|eyJ[\w-]{8,}\.[\w.-]+|(?<=://)[^/\s:@]+:[^/\s@]+(?=@)|((?:api[-_]?key|token|secret|passw(?:or)?d|authorization|bearer)["']?\s*[=:\s]\s*["']?(?:(?:bearer|basic)\s+)?)[^\s"']{6,}|[\w.+-]+@[\w-]+\.[\w.]+|\b[A-Fa-f0-9]{32,}\b''')
clean = lambda s, n=110: SECRET.sub(lambda m: (m[1] or '') + '[hidden]', ' '.join(str(s).split()))[:n].replace('|', '/').replace('`', "'")
SIGNS = {
    'out of memory': r'heap out of memory|\bENOMEM\b|Cannot allocate memory|\bOOMKilled\b|exit code 137\b|\bKilled: 9\b',
    'timed out': r'Command timed out|timed out after \d|\bETIMEDOUT\b|exit code 124\b',
    'disk full': r'\bENOSPC\b|No space left on device',
    'too many open files': r'\bEMFILE\b|Too many open files',
    'port taken': r'\bEADDRINUSE\b|address already in use',
    'rate limited': r'rate limit(?:ed| exceeded)|HTTP 429|\b429 Too Many',
}
SIGNS = {k: re.compile(v, re.I) for k, v in SIGNS.items()}
CORRECTION = re.compile(r"^(?:no\b|nope|don'?t|do not|stop\b|wrong|again\b|still\b|undo|revert|why (?:did|are|is|would)|i (?:said|told|asked)|that'?s not|not what|you (?:forgot|missed|didn'?t|broke))", re.I)
HUMAN = {'AskUserQuestion', 'ExitPlanMode', 'request_user_input'}
SKIP = re.compile(r'^(?:\w+=\S*|sudo|time|timeout|gtimeout|nice|-n|-k|\d+[smh]?|command|exec|env|npx|bunx|cool|then|do|if|while|until|!)$')
QUIET = set('cd export set echo printf source mkdir rm cp mv ls cat head tail sed awk grep rg wc sort uniq cut tr find test [ [[ for done fi else true pwd which touch ln read'.split())
RUNNERS = set('npm pnpm yarn bun git gh cargo go docker make uv pip node swift xcodebuild vercel deno turbo'.split())

def family(cmd):
    """'cd x && FOO=1 nice -n 15 npm run build 2>&1 | tail' becomes 'npm run build', the first step that does real work. ' +' marks a chain with more real steps after it."""
    cmd = re.sub(r'\bgit -C \S+', 'git', cmd)
    cmd = re.sub(r"<<-?\s*[\"']?(\w+)[\"']?.*?(?:\n\1\b|\Z)", ' ', cmd, flags=re.S)
    quiet, real = None, []
    for part in re.split(r'&&|\|\||;|\n|\|', re.sub(r'\$\([^)]*\)|"[^"]*"|\'[^\']*\'', '_', cmd)):
        words = part.split()
        while words and SKIP.match(words[0]): words.pop(0)
        if not words or not re.match(r'[\w./~\[-]', words[0]) or words[0] == '_': continue
        name = os.path.basename(words[0])
        if name in QUIET: quiet = quiet or name; continue
        plain = [w for w in words[1:] if re.match(r'[\w@:./-]+$', w) and not w.startswith('-') and w != '_']
        if name in RUNNERS: real.append(' '.join([name, *plain[:2 if plain[:1] == ['run'] else 1]])[:46])
        else: real.append(' '.join([name, *map(os.path.basename, plain[:1])])[:46] if re.match(r'python3?$', name) else name[:46])
    return real[0] + (' +' if len(set(real)) > 1 else '') if real else quiet or 'shell'

calls, talks, sessions, first, seen, unread = [], [], set(), {}, set(), []
when = lambda s: dt.datetime.fromisoformat(s.replace('Z', '+00:00')) if s else None
text = lambda c: c if isinstance(c, str) else '\n'.join(str(x.get('text', '')) for x in c if isinstance(x, dict)) if isinstance(c, list) else ''
label = f"(?:{'|'.join(map(re.escape, [os.path.basename(root), *a.also]))})"
FOLDER = re.compile(rf'/{label}(?:-[^/]*)?(?:/|$)')  # the project where it was before a move, and its worktrees
MENTION = re.compile(rf'/{label}(?=[/\s"\';)]|$)')
# A session belongs when it ran in the project; a call from elsewhere belongs when it names the project's folder.
mine = lambda cwd, given='': a.all or bool(cwd and ((os.path.realpath(cwd) + '/').startswith(root + '/') or FOLDER.search(cwd))) or bool(MENTION.search(given))

def rows(path):
    try:
        packed = subprocess.Popen(['zstd', '-dcq', path], stdout=subprocess.PIPE, text=True, errors='replace') if path.endswith('.zst') else None
        with packed.stdout if packed else open(path, errors='replace') as f:
            for n, line in enumerate(f, 1):
                try: yield n, json.loads(line)
                except ValueError: pass
        if packed and packed.wait(): unread.append(path)
    except OSError: unread.append(path)

def add(agent, path, n, name, cmd, start, end, out, failed, asked=False):
    if not start or not end or start < since: return
    sessions.add(path)
    calls.append(dict(kind=(family(cmd) if cmd else name) + (' (asked for approval)' if asked else ''), cmd=cmd or name, s=max(0, (end - start).total_seconds()), t=start.timestamp(), out=out, failed=failed, at=f'{path}:{n}', path=path, agent=agent, human=name in HUMAN))

def claude(path):
    open_ = {}
    for n, d in rows(path):
        body, t = (d.get('message') or {}), when(d.get('timestamp'))
        content = body.get('content') if isinstance(body, dict) else None
        here = mine(d.get('cwd'))
        if here and d.get('type') == 'user' and t and t >= since and not d.get('isMeta') and not d.get('isSidechain') and isinstance(content, (str, list)):
            said = text(content).strip()
            if said and CORRECTION.match(said) and d.get('uuid') not in seen: seen.add(d.get('uuid')); talks.append((clean(said, 140), f'{path}:{n}'))
        for b in content if isinstance(content, list) else []:
            if b.get('type') == 'tool_use' and (here or mine(None, json.dumps(b.get('input') or {}))): open_[b['id']] = (b.get('name'), b.get('input') or {}, t)
            elif b.get('type') == 'tool_result' and b.get('tool_use_id') in open_ and b['tool_use_id'] not in seen:
                seen.add(b['tool_use_id']); name, given, start = open_.pop(b['tool_use_id'])
                if given.get('run_in_background'): continue
                add('claude', path, n, name, given.get('command') if name == 'Bash' else None, start, t, text(b.get('content')), bool(b.get('is_error')))

def codex(path):
    open_, cwd = {}, None
    for n, d in rows(path):
        p, t = d.get('payload') or {}, when(d.get('timestamp'))
        if d.get('type') in ('session_meta', 'turn_context'): cwd = p.get('cwd') or cwd
        here = mine(cwd)
        kind = p.get('type')
        if here and kind == 'message' and p.get('role') == 'user' and t and t >= since:
            said = text(p.get('content')).strip()
            if CORRECTION.match(said): talks.append((clean(said, 140), f'{path}:{n}'))
        if kind in ('function_call', 'custom_tool_call') and (here or mine(None, str(p.get('arguments') or p.get('input') or ''))): open_[p.get('call_id')] = (p.get('name'), str(p.get('arguments') or p.get('input') or ''), t)
        elif kind in ('function_call_output', 'custom_tool_call_output') and p.get('call_id') in open_ and p['call_id'] not in seen:
            seen.add(p['call_id']); name, given, start = open_.pop(p['call_id'])
            found = re.search(r'''["']?(?:cmd|command)["']?\s*:\s*(\[.*?\]|"(?:[^"\\]|\\.)*"|`[^`]*`|'[^']*')''', given, re.S)
            cmd = found[1].strip('`"\'').replace('\\n', '\n') if found and not given[found.end():].lstrip().startswith('+') else None
            if not cmd and (wrapped := re.search(r'\)\(\s*`([^`]+)`', given)): cmd = wrapped[1]  # await eval(load(""))(`command`)
            out = text(p.get('output')); code = re.search(r'(?:exit(?:ed with)? code:?|"exit_code":)\s*(\d+)', out)
            add('codex', path, n, name, cmd, start, t, out, bool(code and code[1] != '0'), 'require_escalated' in given)

fresh = lambda p: p.stat().st_mtime >= since.timestamp()
stores = {'Claude Code': ([home / '.claude/projects'], claude), 'Codex': ([home / '.codex/sessions', home / '.codex/archived_sessions'], codex)}
def born(p):  # Codex names files by start time; packing one later must not make it look new
    m = re.search(r'rollout-(\d{4}-\d\d-\d\d)', p.name)
    return min(p.stat().st_mtime, dt.datetime.fromisoformat(m[1]).timestamp()) if m else p.stat().st_mtime
for name, (folders, read) in stores.items():
    files = sorted(p for f in folders if f.exists() for p in f.rglob('*.jsonl*') if p.name.endswith(('.jsonl', '.jsonl.zst')))
    if files: first[name] = (len(files), min(map(born, files)))
    for p in files:
        if fresh(p): read(str(p))

mins = lambda s: f'{s/3600:.1f} h' if s >= 5400 else f'{s/60:.1f} min' if s >= 90 else f'{s:.1f} s'
def waited(calls, gap=0):
    """Clock time, so calls that ran side by side in one session count once. Pauses up to gap seconds are included."""
    total, by = 0, collections.defaultdict(list)
    for c in calls: by[c['path']].append((c['t'], c['t'] + c['s']))
    for spans in by.values():
        end = 0
        for a_, b in sorted(spans): total += max(0, b - (end if a_ - end <= gap else a_)); end = max(end, b)
    return total
short = lambda at: at.replace(str(home), '~')
def table(head, lines):
    print('| ' + ' | '.join(head) + ' |\n|' + '---|' * len(head)); [print('| ' + ' | '.join(map(str, l)) + ' |') for l in lines]; print()

print(f"# Agent history: {'all projects' if a.all else short(root)}, last {a.days} days\n")
for name, (count, oldest) in first.items(): print(f'- {name}: {count} session files kept, oldest {(dt.datetime.now().timestamp() - oldest) / 86400:.0f} days.')
try: keep = json.loads((home / '.claude/settings.json').read_text()).get('cleanupPeriodDays')
except (OSError, ValueError): keep = None
if 'Claude Code' in first: print(f"- Claude Code deletes sessions after {keep or 30} days{'' if keep else ' (the default; set cleanupPeriodDays in ~/.claude/settings.json)'}.")
work = [c for c in calls if not c['human']]
print(f'- {len(sessions)} sessions and {len(work)} finished tool calls matched, {mins(waited(work))} of waiting in about {mins(waited(calls, 300))} of work (pauses over 5 minutes left out). A "+" marks a chain of several commands, so open it to see which was slow. Calls that ran side by side count once, background calls are left out, and a call that waited for a permission prompt looks slow.\n')
if unread: print(f"{len(unread)} session files could not be read{'' if shutil.which('zstd') else ': install zstd to read the packed ones'}.\n")
if len(sessions) < 5 and not a.all: print('Few sessions matched. If the project was renamed or moved, add --also old-name. If the sessions ran elsewhere, try --all.\n')
if not work: raise SystemExit('Nothing to report. Try --all or more --days.')

groups = collections.defaultdict(list)
for c in work: groups[c['kind']].append(c)
print('## Time spent waiting\n')
table(['Call', 'Runs', 'Total', 'Median', 'Slowest', 'Failed', 'Slowest at'], [(f'`{clean(k, 48)}`', len(v), mins(waited(v)), mins(statistics.median(c['s'] for c in v)), mins((m := max(v, key=lambda c: c['s']))['s']), f"{100 * sum(c['failed'] for c in v) // len(v)}%", short(m['at'])) for k, v in sorted(groups.items(), key=lambda kv: -waited(kv[1]))[:a.top]])

repeat = collections.defaultdict(list)
for c in work:
    if c['cmd'] != c['kind'] or ' ' in c['cmd']: repeat[c['path'], c['cmd']].append(c)
again = sorted(((k, v) for k, v in repeat.items() if len(v) > 2), key=lambda kv: -waited(kv[1]))[:a.top]
if again:
    print('## Same command, same session, three or more times\n')
    table(['Command', 'Runs', 'Total', 'Failed', 'Last at'], [(f'`{clean(k[1])}`', len(v), mins(waited(v)), sum(c['failed'] for c in v), short(v[-1]['at'])) for k, v in again])

signs = collections.defaultdict(list)
for c in work:
    for k, r in SIGNS.items():
        if c['failed'] and r.search(c['out'][-4000:]): signs[k].append(c)
    if c['agent'] == 'claude' and c['cmd'] != c['kind'] and (119.5 < c['s'] < 122 or 599.5 < c['s'] < 606): signs['stopped at 2 or 10 minutes, likely a limit'].append(c)
if signs:
    print('## The machine or a limit got in the way\n')
    table(['Sign', 'Times', 'Mostly', 'Example', 'Latest'], [(k, len(v), '`' + collections.Counter(c['kind'] for c in v).most_common(1)[0][0] + '`', f"`{clean(v[-1]['cmd'], 60)}`", short(v[-1]['at'])) for k, v in sorted(signs.items(), key=lambda kv: -len(kv[1]))])

errors = collections.defaultdict(list)
for c in work:
    if not c['failed']: continue
    lines = [l for l in c['out'].splitlines() if l.strip()]
    line = next((l for l in lines if re.search(r'^\W*(?:\w*error|fatal|exception|panic)\b|: error\b|not found|denied|requires? approval|cannot |can.t |no such|does not exist|timed out', l, re.I)), None)
    if not line: continue
    errors[re.sub(r'\d+', 'N', re.sub(r'(?:~|/)[\w./@+-]+', 'PATH', clean(line)))].append(c)
common = sorted(((k, v) for k, v in errors.items() if len({c['path'] for c in v}) > 1), key=lambda kv: -len({c['path'] for c in kv[1]}))[:a.top]
if common:
    print('## Failures seen in more than one session\n')
    table(['Error', 'Times', 'Sessions', 'From', 'Latest'], [(k, len(v), len({c['path'] for c in v}), '`' + clean(collections.Counter(c['kind'] for c in v).most_common(1)[0][0], 48) + '`', short(v[-1]['at'])) for k, v in common])
if talks:
    print(f'## The user corrected the agent ({len(talks)} times)\n')
    for said, at in talks[-a.top:]: print(f'- "{said}" {short(at)}')
