"""Gera RESUMO.md de um lote da nuvem a partir dos result.json."""
import sys, os, json, glob, collections, datetime

d = sys.argv[1]
R = [json.load(open(p, encoding='utf-8')) for p in sorted(glob.glob(os.path.join(d, '*', '*', 'result.json')))]
amb = open(os.path.join(d, 'ambiente.txt'), encoding='utf-8').read() if os.path.exists(os.path.join(d, 'ambiente.txt')) else ''
kv = dict(l.split('=', 1) for l in amb.splitlines() if '=' in l)
relogio = None
if 'inicio' in kv and 'fim' in kv:
    relogio = (datetime.datetime.fromisoformat(kv['fim']) - datetime.datetime.fromisoformat(kv['inicio'])).total_seconds()

print(f'# Lote {os.path.basename(d)} - resumo\n')
print('```\n' + amb.strip() + '\n```\n')
if relogio:
    print(f'Tempo de relógio: {relogio/3600:.2f} h; {len(R)} bugs; {len(R)/(relogio/3600):.1f} bugs/hora\n')
por = collections.defaultdict(list)
for r in R: por[r['projeto']].append(r)
print('| projeto | bugs | ok | falha_build | timeout | sem_testes | outros | ref reproduzida | média s | horas somadas |')
print('|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|')
for p, rs in sorted(por.items()):
    c = collections.Counter(r['status'] for r in rs)
    seg = [r['segundos_total'] for r in rs]
    outros = len(rs) - sum(c[k] for k in ('ok', 'falha_build', 'timeout', 'sem_testes'))
    print(f"| {p} | {len(rs)} | {c['ok']} | {c['falha_build']} | {c['timeout']} | {c['sem_testes']} | {outros} | "
          f"{sum(1 for r in rs if r['ref_reproduzida'])} | {sum(seg)/len(seg):.0f} | {sum(seg)/3600:.2f} |")
print('\n## Bugs que não deram ok\n')
for r in R:
    if r['status'] != 'ok':
        print(f"- `{r['bug']}` ({r['status']}): {r['primeiro_erro'][:200]}")
print('\n## Bugs ok com falhas diferentes da referência\n')
for r in R:
    if r['status'] == 'ok' and r['ref_reproduzida'] is False:
        print(f"- `{r['bug']}`: ausentes {r['ref_ausentes'][:5]}, extras {r['falhas_extras'][:5]}")
