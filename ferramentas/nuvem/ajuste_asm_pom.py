#!/usr/bin/env python3
# Ajuste de retry (rodada jaguar_w01), aplicado DEPOIS de injetar_jaguar2.py e só com AJUSTE_ASM=1.
# Problema: projetos que trazem asm:asm:3.1 transitivo (ASM 3: ClassVisitor é interface) põem essa versão
# antes do org.ow2.asm 9.x que o JaCoCo 0.8.7 do Jaguar 2 usa. A JVM do Surefire falha com
# "ClassProbesVisitor has interface org.objectweb.asm.ClassVisitor as super class" e o listener não grava nada.
# Correção: org.ow2.asm:asm:9.1 como dependência direta de teste, declarada no <dependencies> do projeto
# (dependências diretas vêm antes das transitivas no classpath). Não é o injetor: só acrescenta uma dependência.
# Uso: ajuste_asm_pom.py <pom.xml>   (imprime "ajustado" ou "sem_mudanca")
import re, sys

TAG = re.compile(r'<(/?)(dependencyManagement|pluginManagement|build|plugin|profile|dependencies)\b[^>]*>')
ASM = """<dependency>
      <groupId>org.ow2.asm</groupId>
      <artifactId>asm</artifactId>
      <version>9.1</version>
      <scope>test</scope>
    </dependency>"""

BLK = re.compile(r'<dependency>.*?</dependency>', re.S)
ESCOPO = {'': 0, 'compile': 0, 'provided': 1, 'runtime': 2, 'test': 3}
def chave(bloco):
    # sortpom do projeto: scopeOrder, groupId, artifactId (o injetor usa a mesma regra)
    g = re.search(r'<groupId>([^<]+)</groupId>', bloco).group(1)
    a = re.search(r'<artifactId>([^<]+)</artifactId>', bloco).group(1)
    e = re.search(r'<scope>([^<]+)</scope>', bloco)
    return (ESCOPO.get(e.group(1) if e else '', 4), g, a)
ALVO = (3, 'org.ow2.asm', 'asm')

def main(path):
    txt = open(path, encoding='utf-8', errors='replace').read()
    if re.search(r'<groupId>org\.ow2\.asm</groupId>\s*<artifactId>asm</artifactId>', txt):
        print('sem_mudanca'); return
    pilha = []
    for m in TAG.finditer(txt):
        fecha, nome = m.group(1) == '/', m.group(2)
        if nome == 'dependencies' and not fecha:
            if not any(p in pilha for p in ('dependencyManagement', 'pluginManagement', 'build', 'plugin', 'profile')):
                ini = m.end()
                fim = txt.index('</dependencies>', ini)
                regiao = txt[ini:fim]
                # o sortpom do projeto exige ordem por groupId, artifactId: insere na posição certa
                pos = len(regiao)
                for d in BLK.finditer(regiao):
                    if chave(d.group(0)) > ALVO:
                        pos = d.start(); break
                if pos < len(regiao):
                    novo = txt[:ini] + regiao[:pos] + ASM + "\n    " + regiao[pos:] + txt[fim:]
                elif '</dependency>' in regiao:
                    e = regiao.rfind('</dependency>') + len('</dependency>')
                    novo = txt[:ini] + regiao[:e] + "\n    " + ASM + regiao[e:] + txt[fim:]
                else:
                    novo = txt[:ini] + "\n    " + ASM + "\n  " + txt[fim:]
                open(path, 'w', encoding='utf-8').write(novo)
                print('ajustado'); return
            pilha.append('dependencies')
        elif nome == 'dependencies' and fecha:
            if pilha and pilha[-1] == 'dependencies': pilha.pop()
        elif nome != 'dependencies':
            if fecha:
                if pilha and pilha[-1] == nome: pilha.pop()
            else:
                if not m.group(0).endswith('/>'): pilha.append(nome)
    print('sem_mudanca')

if __name__ == '__main__':
    main(sys.argv[1])
