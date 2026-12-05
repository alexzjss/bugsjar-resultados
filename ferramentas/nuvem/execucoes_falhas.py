"""Lê um log do Maven e imprime, para as execuções do surefire:test, "<ids com falha>|<ids que rodaram teste>" (ids separados por vírgula).
Uso: execucoes_falhas.py maven.log
Serve para o Jaguar 2 quando o módulo tem várias execuções do Surefire (JVMs seguidas): o listener grava target/jaguar2.csv no fim de
cada JVM e a última execução sobrescreve a das anteriores (LOG4J2-1058: a execução test-optional apagava a do teste que falha)."""
import re, sys
bloco = None; falhas = []; rodou = []
for l in open(sys.argv[1], errors='replace'):
    m = re.search(r'--- (?:maven-)?surefire(?:-plugin)?:[\d.]+:test \((\S+)\) @', l)
    if m:
        bloco = m.group(1); continue
    if re.match(r'\[\w+\] --- ', l):
        bloco = None; continue
    if bloco is None:
        continue
    if re.search(r'Tests run:.* - in ', l) and bloco not in rodou:
        rodou.append(bloco)
    if re.search(r'<<< (FAILURE|ERROR)!', l) and bloco not in falhas:
        falhas.append(bloco)
print(','.join(falhas) + '|' + ','.join(rodou))
