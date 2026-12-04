#!/usr/bin/env python3
"""Gera versões CORRIGIDAS (derivadas) de saídas com defeito de formato, sem tocar nos originais (regra do CLAUDE.md).
Saída: resultados/derivados/<lote>/<projeto>/<bug>/jaguar2/<arquivo>[.gz] + LEIA-ME.md com o que foi mudado.

Defeitos tratados (achados por validar_formatos.py):
 1. jaguar2.csv com vírgula decimal: os testes do wicket trocam o Locale padrão da JVM (Locale.setDefault) e o Jaguar 2 formata a
    suspeição com o locale corrente: "classe,59,1,1,3,4,0,353553" (8 campos) em vez de "classe,59,1,1,3,4,0.353553". Junta os dois
    últimos campos com ".".
 2. coverageMatrix.txt com linhas a mais que os nomes (oak): linhas de 1 só campo ("+" ou "-", sem colunas de código) que sobram DEPOIS
    das linhas dos testes nomeados. Só corrige quando todas as linhas irregulares estão depois das N linhas com nome (N = linhas de
    coverageMatrix.testes.txt): descarta as que sobram e deixa as N primeiras. Se alguma irregular está no meio, não mexe (precisa rerodar).
Uso: python3 ferramentas/consolidacao/reparar_saidas.py     (usa dados/validacao_formatos.csv)
"""
import csv, gzip, os, shutil, sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NUV = os.path.join(REPO, 'resultados/nuvem')
DER = os.path.join(REPO, 'resultados/derivados')


def abre(p):
    for q in (p, p + '.gz'):
        if os.path.exists(q):
            return (gzip.open(q, 'rt', errors='replace') if q.endswith('.gz') else open(q, errors='replace')), q
    return None, None


def grava(dest, linhas):
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with gzip.open(dest + '.gz', 'wt') as f:
        f.writelines(linhas)


def locale_csv(d, rel, notas):
    fs = [os.path.join(d, 'jaguar2', x) for x in os.listdir(os.path.join(d, 'jaguar2')) if x.startswith('jaguar2') and '.csv' in x]
    feito = False
    for f in fs:
        fh, _ = abre(f.replace('.gz', ''))
        novas, mudou = [], 0
        for l in fh:
            c = l.rstrip('\n').split(',')
            if len(c) == 8:
                c = c[:6] + [c[6] + '.' + c[7]]; mudou += 1
            novas.append(','.join(c) + '\n')
        if mudou:
            grava(os.path.join(DER, rel, 'jaguar2', os.path.basename(f).replace('.gz', '')), novas)
            notas.append(f'- `{os.path.basename(f)}`: {mudou} linhas com vírgula decimal corrigidas (junta os dois últimos campos com ".").')
            feito = True
    return feito


def matriz_aparada(d, rel, notas):
    fh, _ = abre(os.path.join(d, 'jaguar2', 'coverageMatrix.testes.txt'))
    if fh is None:
        return False
    n = sum(1 for l in fh if l.strip())
    mh, _ = abre(os.path.join(d, 'jaguar2', 'coverageMatrix.txt'))
    if mh is None:
        return False
    linhas = [l for l in mh if l.strip()]
    larg = max(len(l.split()) for l in linhas)
    ruins = [i for i, l in enumerate(linhas) if len(l.split()) != larg]
    if not ruins or any(i < n for i in ruins) or len(linhas) < n:
        return False
    grava(os.path.join(DER, rel, 'jaguar2', 'coverageMatrix.txt'), linhas[:n])
    notas.append(f'- `coverageMatrix.txt`: {len(linhas)} linhas -> {n} (iguala os nomes de `coverageMatrix.testes.txt`); descartadas {len(linhas) - n} linhas finais sem colunas de código.')
    for x in ('coverageMatrix.testes.txt', 'coverageMatrix.colunas.txt'):
        fh, q = abre(os.path.join(d, 'jaguar2', x))
        if fh:
            fh.close()
            shutil.copy(q, os.path.join(DER, rel, 'jaguar2', os.path.basename(q)))
    return True


def main():
    val = list(csv.DictReader(open(os.path.join(REPO, 'dados/validacao_formatos.csv'), encoding='utf-8'), delimiter=';'))
    total = 0
    for r in val:
        notas = []
        if r['jaguar2_problema'].startswith('linha_com_8_campos'):
            import glob
            for d in glob.glob(NUV + '/jaguar_*/' + r['projeto'] + '/' + r['bug']):
                rel = os.path.relpath(d, NUV)
                if locale_csv(d, rel, notas):
                    open(os.path.join(DER, rel, 'LEIA-ME.md'), 'w').write(f"# {r['bug']} (Jaguar 2): saída derivada\n\n" + '\n'.join(notas) + '\n\nOriginal intacto em resultados/nuvem/' + rel + '.\n')
                    total += 1
        notas = []
        if 'linhas_irregulares' in r['fork_problema']:
            import glob
            for d in glob.glob(NUV + '/j2fork_*/' + r['projeto'] + '/' + r['bug']):
                rel = os.path.relpath(d, NUV)
                if matriz_aparada(d, rel, notas):
                    open(os.path.join(DER, rel, 'LEIA-ME.md'), 'w').write(f"# {r['bug']} (fork): matriz derivada\n\n" + '\n'.join(notas) + '\n\nOriginal intacto em resultados/nuvem/' + rel + '.\n')
                    total += 1
    print('bugs com saída derivada:', total, '->', DER)


if __name__ == '__main__':
    main()
