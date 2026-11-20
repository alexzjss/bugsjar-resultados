"""Gera lotes/jaguar_jNN.txt: os bugs com Maven ok (dados/estado_bugs.csv, maven_melhor=ok) divididos em N frentes
independentes, balanceadas pelo tempo do Maven puro medido (nuvem > maven_lotes > mediana do projeto).
Uso (na raiz): python3 ferramentas/consolidacao/gerar_lotes_jaguar.py [N=20] [fator=4]
  fator: estimativa de quanto o Jaguar 2 + Jaguar 1 custam em relação ao Maven puro (só para o cabeçalho)."""
import csv, json, os, sys, statistics, collections

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
J = lambda *p: os.path.join(RAIZ, *p)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 20
FATOR = float(sys.argv[2]) if len(sys.argv) > 2 else 4.0

est = list(csv.DictReader(open(J('dados', 'estado_bugs.csv'), encoding='utf-8'), delimiter=';'))
lotes_mvn = {r['bug']: r for r in csv.DictReader(open(J('resultados', 'maven_lotes', 'resultados.csv'), encoding='utf-8-sig'), delimiter=';')}


def seg_medido(r):
    if r['nuvem_lote']:
        p = J('resultados', 'nuvem', r['nuvem_lote'], r['projeto'], r['bug'], 'result.json')
        if os.path.exists(p):
            s = json.load(open(p, encoding='utf-8')).get('segundos_maven')
            if s:
                return float(s)
    s = lotes_mvn.get(r['bug'], {}).get('segundos')
    return float(s) if s else None


bugs = [r for r in est if r['maven_melhor'] == 'ok']
for r in bugs:
    r['seg'] = seg_medido(r)
med = {p: statistics.median([r['seg'] for r in bugs if r['projeto'] == p and r['seg']] or [300])
       for p in {r['projeto'] for r in bugs}}
for r in bugs:
    r['est'] = r['seg'] or med[r['projeto']]
    r['mods'] = r['modulos'] or '.'

bugs.sort(key=lambda r: -r['est'])
cargas = [[0.0, i, []] for i in range(N)]
for r in bugs:                                   # LPT: o mais longo vai para a frente menos carregada
    c = min(cargas, key=lambda c: (c[0], c[1]))
    c[0] += r['est']; c[2].append(r)

for carga, i, rs in cargas:
    nome = f'jaguar_j{i+1:02d}'
    proj = collections.Counter(r['projeto'] for r in rs)
    with open(J('lotes', nome + '.txt'), 'w', encoding='utf-8') as f:
        f.write(f'# {nome}: Jaguar 2 + Jaguar 1, frente {i+1:02d}/{N}. {len(rs)} bugs com Maven ok '
                f'({", ".join(f"{p} {n}" for p, n in sorted(proj.items()))}).\n')
        f.write(f'# Maven puro somado: {carga/3600:.1f} h; estimativa com Jaguar (x{FATOR:g}): {carga*FATOR/3600:.1f} h de worker. '
                'Formato: projeto bug modulos\n')
        for r in rs:                             # mais longos primeiro (melhor uso dos workers)
            f.write(f"{r['projeto']} {r['bug']} {r['mods']}\n")
    print(f'{nome}: {len(rs):3d} bugs, maven {carga/3600:5.1f} h, estimativa {carga*FATOR/3600:5.1f} h worker')
tot = sum(c[0] for c in cargas)
print(f'total: {len(bugs)} bugs, maven puro {tot/3600:.1f} h; ausentes (Maven não ok): {sum(r["maven_melhor"] != "ok" for r in est)}')
