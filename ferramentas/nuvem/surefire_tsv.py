"""Lê XMLs TEST-*.xml do Surefire e imprime: modulo \t classe \t metodo \t P|F|E|S \t segundos."""
import sys, xml.etree.ElementTree as ET

for path in sys.argv[1:]:
    modulo = path.split('/target/surefire-reports/')[0].lstrip('./') or '.'
    try:
        root = ET.parse(path).getroot()
    except Exception:
        continue
    for tc in root.iter('testcase'):
        r = 'P'
        if tc.find('failure') is not None: r = 'F'
        elif tc.find('error') is not None: r = 'E'
        elif tc.find('skipped') is not None: r = 'S'
        print(f"{modulo}\t{tc.get('classname','')}\t{tc.get('name','')}\t{r}\t{tc.get('time','')}")
