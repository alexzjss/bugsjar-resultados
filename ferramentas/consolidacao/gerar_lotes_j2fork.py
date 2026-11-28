"""Gera lotes/j2fork_fNN.txt: TODOS os bugs do Bugs.jar (dados/estado_bugs.csv, 1158) divididos em N frentes independentes,
balanceadas pelo tempo (nesta ordem): segundos do Maven+Jaguar 2 da rodada anterior (resultados/nuvem/jaguar_*), segundos
do Maven puro, mediana do projeto. Uso (na raiz): python3 ferramentas/consolidacao/gerar_lotes_j2fork.py [N=20]
Os módulos vêm da coluna `modulos` do estado_bugs.csv ('.' = raiz)."""
import csv, glob, json, os, sys, statistics, collections

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
J = lambda *p: os.path.join(RAIZ, *p)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 20

est = list(csv.DictReader(open(J('dados', 'estado_bugs.csv'), encoding='utf-8'), delimiter=';'))
prev = {}
for p in glob.glob(J('resultados', 'nuvem', 'jaguar_*', '*', '*', 'result.json')):
    try:
        r = json.load(open(p, encoding='utf-8'))
        s = r.get('segundos_maven_jaguar2')
        if s:
            prev[r['bug']] = max(prev.get(r['bug'], 0), float(s))
    except Exception:
        pass
lotes_mvn = {r['bug']: r for r in csv.DictReader(open(J('resultados', 'maven_lotes', 'resultados.csv'), encoding='utf-8-sig'), delimiter=';')}


def seg(r):
    if r['bug'] in prev:
        return prev[r['bug']]
    s = lotes_mvn.get(r['bug'], {}).get('segundos')
    if s:
        return float(s) * 2          # Maven puro x2 (o Jaguar 2 anterior custou ~2x o Maven puro nos bugs medidos)
    return None


for r in est:
    r['seg'] = seg(r)
med = {p: statistics.median([r['seg'] for r in est if r['projeto'] == p and r['seg']] or [600]) for p in {r['projeto'] for r in est}}
for r in est:
    r['est'] = (r['seg'] or med[r['projeto']]) * 9     # medido no piloto MATH-723: 412 s com a matriz contra 48 s no Jaguar 2 anterior (8,6x); a matriz reanalisa as classes a cada teste
    r['mods'] = r['modulos'] or '.'

est.sort(key=lambda r: -r['est'])
cargas = [[0.0, i, []] for i in range(N)]
for r in est:                                    # LPT: o mais longo vai para a frente menos carregada
    c = min(cargas, key=lambda c: (c[0], c[1]))
    c[0] += r['est']; c[2].append(r)
for carga, i, rs in cargas:
    nome = f'j2fork_f{i+1:02d}'
    proj = collections.Counter(r['projeto'] for r in rs)
    with open(J('lotes', nome + '.txt'), 'w', encoding='utf-8') as f:
        f.write(f'# {nome}: fork c3nt4ur1 do Jaguar 2 (matriz de cobertura), frente {i+1:02d}/{N}. {len(rs)} bugs '
                f'({", ".join(f"{p} {n}" for p, n in sorted(proj.items()))}).\n')
        f.write(f'# Estimativa: {carga/3600:.1f} h de worker (3 workers: ~{carga/3600/3:.1f} h de relógio). Formato: projeto bug modulos\n')
        for r in rs:
            f.write(f"{r['projeto']} {r['bug']} {r['mods']}\n")
    print(f'{nome}: {len(rs):3d} bugs, estimativa {carga/3600:5.1f} h worker ({carga/3600/3:4.1f} h relógio com 3 workers)')
print(f'total: {len(est)} bugs; com tempo medido: {sum(1 for r in est if r["seg"])}')
