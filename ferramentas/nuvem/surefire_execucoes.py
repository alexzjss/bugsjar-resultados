"""Imprime os ids (uma linha cada) das execuções do maven-surefire-plugin nos poms dados, sem repetir.
Uso: surefire_execucoes.py <pom.xml> [...]   (sem <id>, o Maven usa "default")"""
import sys
import xml.etree.ElementTree as ET

ids = []
for pom in sys.argv[1:]:
    root = ET.parse(pom).getroot()
    ns = root.tag[1:].split('}')[0] if root.tag.startswith('{') else ''
    q = (lambda t: f'{{{ns}}}{t}') if ns else (lambda t: t)
    for p in root.findall(f"{q('build')}/{q('plugins')}/{q('plugin')}"):
        if (p.findtext(q('artifactId')) or '').strip() != 'maven-surefire-plugin':
            continue
        for ex in p.findall(f"{q('executions')}/{q('execution')}"):
            eid = (ex.findtext(q('id')) or '').strip() or 'default'
            if eid not in ids:
                ids.append(eid)
print('\n'.join(ids))
