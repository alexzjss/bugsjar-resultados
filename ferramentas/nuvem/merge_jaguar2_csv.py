"""Soma os espectros de várias rodadas (uma por execução do Surefire) num jaguar2.csv só.
Formato do exportador do Jaguar 2: classe,linha,ef,ep,nf,np,suspeição (Ochiai: ef/sqrt((ef+nf)(ef+ep))).
Os contadores são somados por (classe, linha), porque cada teste roda em exatamente uma rodada; a suspeição é
recalculada com a mesma fórmula. Uso: merge_jaguar2_csv.py <saida.csv> <entrada.csv> [...]"""
import sys, math

saida, entradas = sys.argv[1], sys.argv[2:]
acc = {}
for f in entradas:
    try:
        linhas = open(f, encoding='utf-8', errors='replace').read().splitlines()
    except OSError:
        continue
    for linha in linhas:
        p = linha.strip().split(',')
        if len(p) < 6:
            continue
        try:
            chave = (p[0], int(p[1]))
            ef, ep, nf, np_ = (int(x) for x in p[2:6])
        except ValueError:
            continue
        v = acc.get(chave, [0, 0, 0, 0])
        acc[chave] = [v[0] + ef, v[1] + ep, v[2] + nf, v[3] + np_]
with open(saida, 'w', encoding='utf-8') as o:
    for (cls, ln), (ef, ep, nf, np_) in sorted(acc.items()):
        d = (ef + nf) * (ef + ep)
        s = ef / math.sqrt(d) if d > 0 else 0.0
        o.write(f"{cls},{ln},{ef},{ep},{nf},{np_},{s:.6f}\n")
