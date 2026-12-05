#!/usr/bin/env python3
"""Imprime NOME=VALOR das <environmentVariables> do Surefire/Failsafe de um módulo, lidas do pom efetivo.
Uso: env_surefire.py <pom-efetivo.xml> <diretorio-do-modulo>
O Maven passa essas variáveis ao JVM dos testes; o Jaguar 1 roda o JaguarRunner direto e precisa delas
(ACCUMULO-178: sem ACCUMULO_HOME=../.. o AccumuloClassLoader monitora /lib/ext, o monitor morre com NPE e o teste espera para sempre)."""
import sys, os
import xml.etree.ElementTree as ET

def local(t):
    return t.rsplit('}', 1)[-1]

def filhos(e, nome):
    return [c for c in e if local(c.tag) == nome]

def main():
    pom, md = sys.argv[1], os.path.realpath(sys.argv[2])
    try:
        raiz = ET.parse(pom).getroot()
    except Exception:
        return
    projetos = [raiz] if local(raiz.tag) == 'project' else [p for p in raiz.iter() if local(p.tag) == 'project']
    for p in projetos:
        build = (filhos(p, 'build') or [None])[0]
        d = (filhos(build, 'directory') or [None])[0] if build is not None else None
        if d is None or os.path.realpath(d.text.strip()) != os.path.join(md, 'target'):
            continue
        vistos = {}
        for ev in p.iter():
            if local(ev.tag) != 'environmentVariables':
                continue
            for v in ev:
                if v.text is not None and '\n' not in v.text.strip():
                    vistos[local(v.tag)] = v.text.strip()
        for k, v in vistos.items():
            print(f'{k}={v}')
        return

main()
