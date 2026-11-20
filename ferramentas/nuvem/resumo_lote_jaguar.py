"""Gera RESUMO.md de um lote Jaguar (rodar_bug_jaguar.sh) a partir dos result.json."""
import sys, os, json, glob, collections, datetime

d = sys.argv[1]
R = [json.load(open(p, encoding='utf-8')) for p in sorted(glob.glob(os.path.join(d, '*', '*', 'result.json')))]
amb = open(os.path.join(d, 'ambiente.txt'), encoding='utf-8').read() if os.path.exists(os.path.join(d, 'ambiente.txt')) else ''
kv = dict(l.split('=', 1) for l in amb.splitlines() if '=' in l)
relogio = None
if 'inicio' in kv and 'fim' in kv:
    relogio = (datetime.datetime.fromisoformat(kv['fim']) - datetime.datetime.fromisoformat(kv['inicio'])).total_seconds()

print(f'# Lote {os.path.basename(d)} - resumo (Jaguar 2 + Jaguar 1)\n')
print('```\n' + amb.strip() + '\n```\n')
if relogio and R:
    print(f'Tempo de relógio: {relogio/3600:.2f} h; {len(R)} bugs; {len(R)/(relogio/3600):.1f} bugs/hora\n')
por = collections.defaultdict(list)
for r in R:
    por[r['projeto']].append(r)
print('| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |')
print('|---|--:|--:|--:|--:|--:|--:|--:|--:|')
tot = collections.Counter()
for p, rs in sorted(por.items()):
    seg = [r['segundos_total'] for r in rs]
    c = {'bugs': len(rs), 'mvn': sum(r['status'] == 'ok' for r in rs), 'j2': sum(r['jaguar2'] == 'ok' for r in rs),
         'j1': sum(r['jaguar1'] == 'ok' for r in rs), 'ambos': sum(r['jaguar1'] == 'ok' and r['jaguar2'] == 'ok' for r in rs),
         'ref': sum(1 for r in rs if r['ref_reproduzida']), 'seg': sum(seg)}
    tot.update(c)
    print(f"| {p} | {c['bugs']} | {c['mvn']} | {c['j2']} | {c['j1']} | {c['ambos']} | {c['ref']} | "
          f"{c['seg']/len(rs)/60:.1f} | {c['seg']/3600:.2f} |")
if R:
    print(f"| **total** | **{tot['bugs']}** | **{tot['mvn']}** | **{tot['j2']}** | **{tot['j1']}** | **{tot['ambos']}** | "
          f"**{tot['ref']}** | **{tot['seg']/len(R)/60:.1f}** | **{tot['seg']/3600:.2f}** |")

print('\n## Status por ferramenta\n')
for k in ('status', 'jaguar2', 'jaguar1'):
    print(f"- {k}: " + ', '.join(f'{s} {n}' for s, n in collections.Counter(r[k] for r in R).most_common()))

print('\n## Bugs em que algum Jaguar não deu ok\n')
for r in R:
    if r['jaguar2'] != 'ok' or r['jaguar1'] != 'ok':
        print(f"- `{r['bug']}` maven={r['status']} jaguar2={r['jaguar2']} jaguar1={r['jaguar1']}: "
              f"{(r['primeiro_erro'] or r.get('jaguar1_primeiro_erro', ''))[:180]}")
