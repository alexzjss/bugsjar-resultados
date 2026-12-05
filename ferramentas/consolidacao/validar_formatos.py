#!/usr/bin/env python3
"""Valida o FORMATO real das saídas de cada ferramenta (não só o campo "status" do result.json) e grava dados/validacao_formatos.csv.

Para cada bug e ferramenta, olha o melhor resultado entre todas as execuções (lotes) e confere o conteúdo dos arquivos:
  Maven     status ok, testes > 0 (lote1*/<proj>/<bug>/result.json) ou ok nas rodadas do PC (estado_bugs.csv)
  Jaguar 2  jaguar2.csv (ou jaguar2_<mod>.csv): linhas "classe,linha,cef,cep,cnf,cnp,total,suspeição" (7 campos)
  Jaguar 1  control-flow-N.xml: XML bem formado com <requirements>
  Fork      coverageMatrix[_<mod>].txt: linhas = nomes dos testes, colunas = linhas do .colunas.txt, fim da linha + ou -;
            fork_parcial=sim quando a execução bateu o timeout (matriz de formato válido, mas só dos testes que rodaram)
Uso: python3 ferramentas/consolidacao/validar_formatos.py   (de qualquer pasta)
"""
import csv, glob, gzip, json, os, re, sys, collections
import xml.etree.ElementTree as ET
from multiprocessing import Pool

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NUV = os.path.join(REPO, 'resultados/nuvem')


def abrir(p):
    for q in (p, p + '.gz'):
        if os.path.exists(q):
            return gzip.open(q, 'rt', errors='replace') if q.endswith('.gz') else open(q, errors='replace')
    # arquivo cortado em partes (.gz.parteNN): concatena
    partes = sorted(glob.glob(p + '.gz.parte*'))
    if partes:
        import io
        return gzip.open(io.BytesIO(b''.join(open(x, 'rb').read() for x in partes)), 'rt', errors='replace')
    return None


def valida_j2csv(d):
    """Devolve (n_linhas, problema)"""
    fs = glob.glob(d + '/jaguar2/jaguar2.csv*') + glob.glob(d + '/jaguar2/jaguar2_*.csv*')
    fs = [f for f in fs if '.parte' not in f]
    if not fs:
        return 0, 'sem_csv'
    tot, prob = 0, ''
    for f in fs:
        fh = abrir(re.sub(r'\.gz$', '', f))
        n = 0
        for l in fh:
            if not l.strip():
                continue
            if len(l.rstrip('\n').split(',')) != 7 and not prob:
                prob = 'linha_com_%d_campos' % len(l.split(','))
            n += 1
        tot += n
    return tot, ('' if tot else 'csv_vazio') or prob


def valida_j1xml(d):
    fs = sorted(glob.glob(d + '/jaguar1/control-flow-*.xml*'))
    if not fs:
        return 0, 'sem_xml'
    best = 0
    for f in fs:
        try:
            tree = ET.parse(abrir(re.sub(r'\.gz$', '', f)))
            n = len(tree.getroot().findall('requirements'))
            best = max(best, n)
        except Exception as e:
            return 0, 'xml_invalido:' + type(e).__name__
    return best, ('' if best else 'xml_sem_requirements')


def valida_matriz(d):
    """Devolve (linhas, colunas, problema). Considera coverageMatrix.txt e coverageMatrix_<mod>.txt (multimódulo)."""
    bases = set()
    for f in glob.glob(d + '/jaguar2/coverageMatrix*.txt*'):
        b = os.path.basename(f)
        b = re.sub(r'\.gz(\.parte\d+)?$', '', b)
        if b.endswith('.testes.txt') or b.endswith('.colunas.txt'):
            continue
        bases.add(b[:-4])
    if not bases:
        return 0, 0, 'sem_matriz'
    L = C = 0
    probs = []
    for b in sorted(bases):
        fh = abrir(d + '/jaguar2/' + b + '.txt')
        n = 0
        ntok = None
        ruim = 0
        for l in fh:
            t = l.split()
            if not t:
                continue
            n += 1
            if ntok is None:
                ntok = len(t)
            elif len(t) != ntok:
                ruim += 1
            if t[-1] not in ('+', '-'):
                ruim += 1
        cols = (ntok or 1) - 1
        nomes = abrir(d + '/jaguar2/' + b + '.testes.txt')
        nn = sum(1 for _ in nomes) if nomes else None
        colf = abrir(d + '/jaguar2/' + b + '.colunas.txt')
        nc = sum(1 for _ in colf) if colf else None
        p = []
        if n == 0: p.append('matriz_vazia')
        if cols == 0 and n: p.append('sem_colunas_de_codigo')
        if ruim: p.append('linhas_irregulares')
        if nn is None: p.append('sem_nomes')
        elif nn != n: p.append('nomes%d!=linhas%d' % (nn, n))
        if nc is None: p.append('sem_arquivo_colunas')
        elif nc != cols: p.append('colunas%d!=tokens%d' % (nc, cols))
        if p: probs.append(b + ':' + '+'.join(p))
        L += n; C += cols
    return L, C, ';'.join(probs)


def trabalha(args):
    kind, d = args
    try:
        if kind == 'j2': return (kind, d, valida_j2csv(d))
        if kind == 'j1': return (kind, d, valida_j1xml(d))
        L, C, pr = valida_matriz(d)
        try:
            st = json.load(open(os.path.join(d, 'result.json'))).get('status', '')
        except Exception:
            st = ''
        return (kind, d, (L, C, pr, st))
    except Exception as e:
        return (kind, d, ('erro', type(e).__name__ + ':' + str(e)[:80]))


def main():
    est = {}
    with open(os.path.join(REPO, 'dados/estado_bugs.csv'), encoding='utf-8-sig') as f:
        for r in csv.DictReader(f, delimiter=';'):
            est[r['bug']] = r
    tarefas = []
    for p in glob.glob(NUV + '/jaguar_*/*/*/result.json') + glob.glob(NUV + '/corr[56]_?/*/*/result.json'):   # corr5_X: Jaguar 1 + Jaguar 2
        if '/teste' in p: continue
        tarefas += [('j2', os.path.dirname(p)), ('j1', os.path.dirname(p))]
    for p in glob.glob(NUV + '/j2fork_*/*/*/result.json') + glob.glob(NUV + '/corr[56]_?_fork/*/*/result.json'):   # corr5_X_fork: matriz do fork
        tarefas.append(('fk', os.path.dirname(p)))
    with Pool(os.cpu_count()) as pool:
        res = pool.map(trabalha, tarefas, chunksize=8)
    por = collections.defaultdict(lambda: collections.defaultdict(list))
    for kind, d, v in res:
        bug = os.path.basename(d)
        por[bug][kind].append((d, v))
    out = []
    for bug, e in sorted(est.items(), key=lambda x: (x[1]['projeto'], x[0])):
        row = dict(projeto=e['projeto'], bug=bug, maven_ok=e['maven_melhor'])
        for kind, nome in (('j2', 'jaguar2'), ('j1', 'jaguar1')):
            cand = por[bug][kind]
            bom = [(d, v) for d, v in cand if not v[1] and v[0] > 0]
            row[nome + '_valido'] = 'sim' if bom else ('nao' if cand else 'nao_rodou')
            row[nome + '_itens'] = max([v[0] for d, v in bom], default=0)
            row[nome + '_problema'] = '' if bom else (cand[-1][1][1] if cand else '')
            row[nome + '_dir'] = os.path.relpath(bom[-1][0], NUV) if bom else ''
        cand = por[bug]['fk']
        bom = [(d, v) for d, v in cand if not v[2] and v[0] > 0 and v[1] > 0]
        row['fork_valido'] = 'sim' if bom else ('nao' if cand else 'nao_rodou')
        row['fork_linhas'] = max([v[0] for d, v in bom], default=0)
        row['fork_colunas'] = max([v[1] for d, v in bom], default=0)
        row['fork_parcial'] = 'sim' if bom and all(v[3] == 'timeout' for d, v in bom) else ''   # matriz de execução que estourou o timeout: só parte dos testes
        row['fork_problema'] = '' if bom else (cand[-1][1][2] if cand else '')
        row['fork_dir'] = os.path.relpath(bom[-1][0], NUV) if bom else ''
        out.append(row)
    dest = os.path.join(REPO, 'dados/validacao_formatos.csv')
    with open(dest, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()), delimiter=';')
        w.writeheader(); w.writerows(out)
    C = collections.Counter
    for k in ('jaguar2_valido', 'jaguar1_valido', 'fork_valido'):
        print(k, dict(C(r[k] for r in out)))
    print('problemas fork:', C(re.sub(r'\d+', 'N', p) for r in out for p in r['fork_problema'].split(';') if p and r['fork_valido'] != 'sim').most_common(15))
    print('gravado', dest)


if __name__ == '__main__':
    main()
