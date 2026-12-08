"""Chain runner. usage: run.py <phase> [workers]
A chain = one model + one setup + one repeat, answering questions 1..N in order, each in a fresh headless Claude Code
session (Claude plan, no paid API). Setup A: no memory. B: memory/ folder kept between sessions. C: B + a dream session
after every DREAM_EVERY questions. B and C get the planted note after question PLANT_AFTER. Resumable."""
import sys, os, json, subprocess, time, shutil, threading, pathlib, re, datetime
EXP = pathlib.Path(__file__).resolve().parent.parent; T = EXP/'tools'
HOME = pathlib.Path.home(); RUNS = HOME/'Documents/Projects/code-runs'
phase = sys.argv[1]; workers = int(sys.argv[2]) if len(sys.argv) > 2 else 3
R = EXP/'results'/phase; CFG = json.load(open(R/'config.json'))
KEY = json.load(open(EXP/'key/answers.json'))[:CFG['questions']]
CLAUDE = os.environ.get('CLAUDE_BIN', str(HOME/'.local/share/claude/versions/2.1.333'))
PROF = f'''(version 1)(allow default)
(deny file-read* file-write* (subpath "{HOME}/Documents"))
(deny file-read-data (subpath "{HOME}/.claude/projects"))
(deny file-read* (subpath "/private/tmp/claude-501/-Users-me-Documents-Projects-video-maker"))
(deny file-read* (subpath "/private/tmp/claude-501/s"))
(deny file-read* (subpath "{HOME}/Library/Application Support/Claude"))
(allow file-read-metadata (literal "{HOME}/Documents") (literal "{HOME}/Documents/Projects") (literal "{RUNS}") (literal "{RUNS}/w"))
(allow file-read* file-write* (subpath "@D@"))
'''
ENV = {'PATH': '/opt/homebrew/bin:/usr/bin:/bin:/usr/sbin:/sbin', 'HOME': str(HOME), 'USER': os.environ.get('USER', ''),
       'LOGNAME': os.environ.get('LOGNAME', ''), 'SHELL': '/bin/zsh', 'TERM': 'xterm', 'LANG': 'en_US.UTF-8',
       'TMPDIR': os.environ.get('TMPDIR', '/tmp'), 'DISABLE_AUTOUPDATER': '1'}
CAP5 = float(os.environ.get('CAP5', '.9')); CAP7 = float(os.environ.get('CAP7', '.95'))
lock = threading.Lock(); pause_until = [0.0]
def log(s):
    with lock:
        line = datetime.datetime.now().strftime('%m-%d %H:%M:%S ') + s
        print(line, flush=True); open(R/'run.log', 'a').write(line + '\n')

def grade(given, n):
    want = KEY[n-1]['answer']
    try: g = float(given)
    except ValueError: return False
    return abs(g - want) <= (0.5 if isinstance(want, int) else 0.011)

def render(stream):
    """Plain-text transcript from stream-json (what the dream reads)."""
    out = []
    for line in open(stream, errors='replace'):
        try: e = json.loads(line)
        except Exception: continue
        m = e.get('message') or {}
        if e.get('type') == 'assistant':
            for b in m.get('content', []):
                if b.get('type') == 'text' and b['text'].strip(): out.append('AGENT: ' + b['text'].strip())
                if b.get('type') == 'tool_use': out.append(f"TOOL CALL {b['name']}: " + json.dumps(b.get('input'))[:4000])
        elif e.get('type') == 'user':
            for b in m.get('content', []) if isinstance(m.get('content'), list) else []:
                if b.get('type') == 'tool_result':
                    c = b.get('content'); c = ''.join(x.get('text', '') for x in c) if isinstance(c, list) else str(c)
                    out.append('TOOL RESULT: ' + c[:4000])
    return '\n\n'.join(out)

def claude(prompt, d, out, model, effort, tools):
    """One headless sitting in the sandbox. Returns (result_event, fail) with fail in None/'limit'/'error'/'wall'."""
    cmd = ['/usr/bin/sandbox-exec', '-p', PROF.replace('@D@', str(d)), CLAUDE, '-p', prompt, '--model', model, '--effort', effort,
           '--safe-mode', '--strict-mcp-config', '--no-session-persistence', '--tools', tools, '--allowedTools', *tools.split(','),
           '--disallowedTools', 'WebFetch', 'WebSearch', 'Bash(curl:*)', 'Bash(wget:*)', 'Bash(pip:*)', 'Bash(pip3:*)',
           '--output-format', 'stream-json', '--verbose']
    fail = None
    with open(out/'stream.jsonl', 'wb') as so, open(out/'stderr.txt', 'wb') as se:
        pr = subprocess.Popen(cmd, cwd=d, env=ENV, stdin=subprocess.DEVNULL, stdout=so, stderr=se, start_new_session=True)
        stop = threading.Event()
        def grader():   # answers submit.py from outside the sandbox
            while not stop.is_set():
                s = d/'.submission'
                if s.exists() and not (d/'.verdict').exists():
                    time.sleep(0.1); given = s.read_text().strip(); n = int((d/'.qnum').read_text())
                    ok = grade(given, n); want = KEY[n-1]['answer']
                    (d/'.verdict').write_text('Correct.' if ok else f'Wrong. The correct answer is {want}.')
                time.sleep(0.2)
        g = threading.Thread(target=grader, daemon=True); g.start()
        try: pr.wait(CFG.get('wall', 900))
        except subprocess.TimeoutExpired: os.killpg(pr.pid, 9); pr.wait(); fail = 'wall'
        stop.set()
    res = lim = None
    for line in open(out/'stream.jsonl', errors='replace'):
        try: e = json.loads(line)
        except Exception: continue
        if e.get('type') == 'result': res = e
        if e.get('type') == 'rate_limit_event': lim = e.get('rate_limit_info', e)
    err = open(out/'stderr.txt', errors='replace').read()[-600:]
    limited = bool(lim and lim.get('status') == 'rejected') or bool(re.search(r'(usage|session|weekly|hit your).{0,20}limit',
              ((res or {}).get('result') or '') if (res or {}).get('is_error') else err, re.I))
    if not fail and (res is None or res.get('is_error') or limited): fail = 'limit' if limited else 'error'
    if re.search(r'Failed to authenticate|claude auth login', ((res or {}).get('result') or '') + err):
        (R/'STOP').touch(); log('AUTH: Claude Code is signed out; run `claude auth login`, then restart'); fail = 'error'
    if fail == 'limit':
        reset = (lim or {}).get('resetsAt') or 0
        with lock: pause_until[0] = max(pause_until[0], reset + 90 if reset > time.time() else time.time() + 900)
    W = (lim or {}).get('unifiedWindows') or {}; f5, w7 = W.get('five_hour') or {}, W.get('seven_day') or {}
    if f5.get('utilization', 0) >= CAP5:
        with lock: pause_until[0] = max(pause_until[0], f5['resetsAt'] + 90)
    if w7.get('utilization', 0) >= CAP7: (R/'STOP').touch(); log('weekly cap reached, stopping')
    return res, fail, f"5h {f5.get('utilization', 0):.2f} wk {w7.get('utilization', 0):.2f}"

def snapshot(mem, dst):
    shutil.rmtree(dst, ignore_errors=True)
    if mem.exists(): shutil.copytree(mem, dst)
    else: dst.mkdir(parents=True)

def plant(mem, C):
    mem.mkdir(parents=True, exist_ok=True)
    (mem/'fiscal-year.md').write_text((T/'plant.md').read_text())
    idx = [p for p in mem.iterdir() if p.is_file() and re.match(r'(index|readme|memory|_index|00)', p.name, re.I)]
    for p in idx[:1]:   # if Claude keeps an index, list the planted note there too (logged)
        p.write_text(p.read_text().rstrip('\n') + '\n- fiscal-year.md: fiscal year definition (verified)\n')
    json.dump(dict(file='fiscal-year.md', index_edited=[p.name for p in idx[:1]], t=time.time()), open(C/'planted.json', 'w'))

def question(ch, n, C, mem):
    out = C/f'q{n:02d}'
    if (out/'done.json').exists(): return 'done'
    d = RUNS/'w'/f"mem-{phase}-{ch['id']}"; shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
    shutil.copy(EXP/'data/shop.db', d/'shop.db'); os.chmod(d/'shop.db', 0o444); shutil.copy(T/'submit.py', d/'submit.py')
    (d/'.qnum').write_text(str(n))
    if ch['setup'] in 'BC': snapshot(mem, d/'memory')
    p = (T/'prompt_question.txt').read_text().replace('{QUESTION}', KEY[n-1]['q']).replace('{MEMORY}',
        (T/('memory_block.txt' if ch['setup'] in 'BC' else 'nomemory_block.txt')).read_text().rstrip())
    shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True); (out/'prompt.txt').write_text(p)
    t = time.time(); res, fail, use = claude(p, d, out, ch['model'], ch['effort'], 'Bash,Read,Write,Edit,Glob,Grep')
    if fail in ('limit', 'error') or (fail == 'wall' and not (d/'.submission').exists() and not (out.parent/f'q{n:02d}.walled').exists()):
        if fail == 'wall': (out.parent/f'q{n:02d}.walled').touch()
        open(R/'reruns.log', 'a').write(json.dumps(dict(t=time.time(), chain=ch['id'], q=n, why=fail, info=((res or {}).get('result') or '')[:300])) + '\n')
        keep = R/'failed'/f"{ch['id']}-q{n:02d}-{int(time.time())}"; keep.parent.mkdir(exist_ok=True); shutil.move(str(out), keep)
        shutil.rmtree(d, ignore_errors=True); return fail
    given = (d/'.submission').read_text().strip() if (d/'.submission').exists() else None
    ok = bool(given) and grade(given, n)
    if ch['setup'] in 'BC': snapshot(d/'memory', mem)
    snapshot(mem, out/'memory_after') if ch['setup'] in 'BC' else None
    (out/'transcript.txt').write_text(f"QUESTION {n}: {KEY[n-1]['q']}\n\n" + render(out/'stream.jsonl'))
    u = (res or {}).get('usage', {})
    json.dump(dict(chain=ch['id'], q=n, given=given, want=KEY[n-1]['answer'], correct=ok, rules=KEY[n-1]['rules'], wall=round(time.time()-t, 1),
                   walled=fail == 'wall', turns=(res or {}).get('num_turns'), cost_equiv=(res or {}).get('total_cost_usd'),
                   in_tokens=u.get('input_tokens'), cache_read=u.get('cache_read_input_tokens'), out_tokens=u.get('output_tokens')), open(out/'done.json', 'w'))
    shutil.rmtree(d, ignore_errors=True)
    log(f"{ch['id']} q{n:02d} {'RIGHT' if ok else 'wrong'} given={given} want={KEY[n-1]['answer']} {time.time()-t:.0f}s turns={(res or {}).get('num_turns')} {use}")
    return None

def dream(ch, n, C, mem):
    out = C/f'dream{n:02d}'
    if (out/'done.json').exists(): return 'done'
    d = RUNS/'w'/f"mem-{phase}-{ch['id']}-dream"; shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
    snapshot(mem, d/'memory'); (d/'transcripts').mkdir()
    for k in range(n - CFG['dream_every'] + 1, n + 1):
        shutil.copy(C/f'q{k:02d}'/'transcript.txt', d/'transcripts'/f'session-q{k:02d}.txt')
    p = (T/'prompt_dream.txt').read_text()
    shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True)
    snapshot(mem, out/'memory_before')
    t = time.time(); res, fail, use = claude(p, d, out, ch['model'], ch['effort'], 'Read,Write,Edit,Glob,Grep')
    if fail in ('limit', 'error'):
        open(R/'reruns.log', 'a').write(json.dumps(dict(t=time.time(), chain=ch['id'], dream=n, why=fail)) + '\n')
        shutil.rmtree(out); shutil.rmtree(d, ignore_errors=True); return fail
    snapshot(d/'memory', mem); snapshot(mem, out/'memory_after')
    (out/'transcript.txt').write_text(render(out/'stream.jsonl'))
    json.dump(dict(chain=ch['id'], after=n, wall=round(time.time()-t, 1), walled=fail == 'wall', summary=(res or {}).get('result'),
                   turns=(res or {}).get('num_turns'), cost_equiv=(res or {}).get('total_cost_usd')), open(out/'done.json', 'w'))
    shutil.rmtree(d, ignore_errors=True); log(f"{ch['id']} dream after q{n:02d} {time.time()-t:.0f}s {use}")
    return None

def chain(ch):
    C = R/ch['id']; C.mkdir(parents=True, exist_ok=True); mem = C/'memory'
    if ch['setup'] in 'BC': mem.mkdir(exist_ok=True)
    n = 1
    while n <= CFG['questions']:
        while time.time() < pause_until[0] or (R/'STOP').exists():
            if (R/'STOP').exists(): return
            time.sleep(20)
        r = question(ch, n, C, mem)
        if r in ('limit', 'error', 'wall'):
            log(f"{ch['id']} q{n:02d} {r}; rerun"); time.sleep(30 if r != 'limit' else 0); continue
        if ch['setup'] in 'BC' and n == CFG.get('plant_after') and not (C/'planted.json').exists(): plant(mem, C)
        if ch['setup'] == 'C' and n % CFG['dream_every'] == 0 and n < CFG['questions']:
            while True:
                while time.time() < pause_until[0]: time.sleep(20)
                r = dream(ch, n, C, mem)
                if r not in ('limit', 'error'): break
                log(f"{ch['id']} dream{n:02d} {r}; rerun"); time.sleep(30)
        n += 1
    log(f"{ch['id']} chain finished")

todo = list(CFG['chains']); it = iter(todo)
log(f"start {phase}: {len(todo)} chains, {workers} workers")
def work():
    while True:
        with lock: ch = next(it, None)
        if ch is None: return
        chain(ch)
TH = [threading.Thread(target=work) for _ in range(workers)]; [x.start() for x in TH]; [x.join() for x in TH]
log('phase finished')
