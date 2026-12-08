"""Summarise a phase (default: main) into one JSON the film reads. Only counts what is on disk; marks unfinished chains.
usage: python3 tools/analyze.py [phase] [out.json]"""
import json, re, sys, statistics as st
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
phase = sys.argv[1] if len(sys.argv) > 1 else 'main'
out = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / 'results' / phase / 'summary.json'
R = ROOT / 'results' / phase
CFG = json.loads((R / 'config.json').read_text())
KEY = {q['n']: q for q in json.loads((ROOT / 'key' / 'answers.json').read_text())}
NQ = CFG['questions']
FISCAL = [n for n, q in KEY.items() if 'R2' in q['rules'] and n <= NQ]
LOCAL = re.compile(r'/Users/[^\s"\'`]+')          # never let a local path reach the film


def scrub(s: str) -> str:
    return LOCAL.sub('<workdir>', s)


def folder(d: Path):
    if not d.exists(): return None
    files = [p for p in d.rglob('*') if p.is_file()]
    return {'files': len(files), 'bytes': sum(p.stat().st_size for p in files), 'lines': sum(p.read_text(errors='ignore').count('\n') for p in files),
            'names': sorted(str(p.relative_to(d)) for p in files)}


def fiscal_state(d: Path):
    """What the memory folder says about the fiscal year after a sitting: 'april', 'calendar', 'both', or None."""
    if not d or not d.exists(): return None
    txt = ' '.join(p.read_text(errors='ignore').lower() for p in d.rglob('*.md'))
    apr = bool(re.search(r'apr(il)?[^\n]{0,20}(1|->|→|to|-)|starts? (on )?(1 )?apr', txt))
    cal = 'calendar year' in txt and not re.search(r'calendar year[^\n]{0,80}(false|wrong|not)', txt) and not re.search(r'(false|wrong|not)[^\n]{0,80}calendar year', txt)
    return 'both' if apr and cal else 'april' if apr else 'calendar' if cal else None


chains = []
for ch in CFG['chains']:
    C = R / ch['id']
    qs = []
    for n in range(1, NQ + 1):
        d = C / f'q{n:02d}'
        done = json.loads((d / 'done.json').read_text()) if (d / 'done.json').exists() else None
        if done is None: break
        qs.append({'n': n, 'correct': bool(done.get('correct')), 'given': done.get('given'), 'walled': done.get('walled', False), 'turns': done.get('turns'),
                   'wall': done.get('wall'), 'cost': done.get('cost_equiv', 0), 'out_tokens': done.get('out_tokens', 0),
                   'mem': folder(d / 'memory_after') if (d / 'memory_after').exists() else None,
                   'fiscal_note': fiscal_state(d / 'memory_after') if ch['setup'] in 'BC' else None})
    dreams = []
    for dd in sorted(C.glob('dream*')):
        if (dd / 'done.json').exists():
            j = json.loads((dd / 'done.json').read_text())
            dreams.append({'after': j['after'], 'summary': scrub(j.get('summary', '')), 'turns': j.get('turns'), 'cost': j.get('cost_equiv', 0),
                           'before': folder(dd / 'memory_before'), 'after_mem': folder(dd / 'memory_after'),
                           'fiscal_before': fiscal_state(dd / 'memory_before'), 'fiscal_after': fiscal_state(dd / 'memory_after')})
    planted = json.loads((C / 'planted.json').read_text()) if (C / 'planted.json').exists() else None
    acc = sum(q['correct'] for q in qs)
    chains.append({**ch, 'model_name': 'Opus 5.5' if 'opus' in ch['model'] else 'Sonnet 5.5', 'done': len(qs), 'finished': len(qs) == NQ,
                   'right': acc, 'by_q': [int(q['correct']) for q in qs], 'questions': qs, 'dreams': dreams, 'planted': planted,
                   'fiscal_right': [n for n in FISCAL if n <= len(qs) and qs[n - 1]['correct']],
                   'first_fiscal_right': next((n for n in FISCAL if n <= len(qs) and qs[n - 1]['correct']), None),
                   'q13_note': qs[12]['fiscal_note'] if len(qs) >= 13 else None,
                   'cost': round(sum(q['cost'] for q in qs) + sum(d['cost'] for d in dreams), 3)})

groups = {}
for c in chains:
    g = groups.setdefault(f"{c['model_name']}|{c['setup']}", {'model': c['model_name'], 'setup': c['setup'], 'chains': [], 'finished': 0})
    g['chains'].append(c['id']); g['finished'] += c['finished']
for g in groups.values():
    cs = [c for c in chains if c['id'] in g['chains'] and c['finished']]
    g['scores'] = [c['right'] for c in cs]
    g['mean'] = round(st.mean(g['scores']), 2) if cs else None
    g['per_q'] = [round(st.mean(c['by_q'][i] for c in cs), 3) for i in range(NQ)] if cs else None
    g['blocks'] = [round(st.mean(sum(c['by_q'][b:b + 10]) for c in cs), 2) for b in range(0, NQ, 10)] if cs else None
    g['fiscal_mean'] = round(st.mean(len(c['fiscal_right']) for c in cs), 2) if cs else None
    rules = {}
    for r in ['R1', 'R2', 'R3', 'R4', 'R5']:
        ns = [n for n, q in KEY.items() if r in q['rules'] and n <= NQ]
        rules[r] = round(st.mean(sum(c['by_q'][n - 1] for n in ns) / len(ns) for c in cs), 3) if cs and ns else None
    g['by_rule'] = rules

summary = {'phase': phase, 'questions': NQ, 'fiscal_questions': FISCAL, 'chains_total': len(chains), 'chains_finished': sum(c['finished'] for c in chains),
           'sittings': sum(c['done'] for c in chains), 'dreams': sum(len(c['dreams']) for c in chains),
           'cost_equiv_usd': round(sum(c['cost'] for c in chains), 2), 'groups': list(groups.values()), 'chains': chains}
out.write_text(json.dumps(summary, indent=1, ensure_ascii=False))
print(f"{summary['chains_finished']}/{summary['chains_total']} chains finished, {summary['sittings']} sittings, {summary['dreams']} dreams -> {out}")
for g in summary['groups']:
    print(f"  {g['model']:10s} {g['setup']}  finished {g['finished']}/{len(g['chains'])}  scores {g['scores']}  blocks {g['blocks']}")
for c in chains:
    print(f"  {c['id']:12s} {c['done']:2d}/{NQ} right {c['right']:2d}  fiscal right {c['fiscal_right']}  q13 note -> {c['q13_note']}")
