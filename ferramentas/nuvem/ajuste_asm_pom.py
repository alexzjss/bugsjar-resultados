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
BLOCO = """
    <dependency>
      <groupId>org.ow2.asm</groupId>
      <artifactId>asm</artifactId>
      <version>9.1</version>
      <scope>test</scope>
    </dependency>"""

def main(path):
    txt = open(path, encoding='utf-8', errors='replace').read()
    if re.search(r'<artifactId>asm</artifactId>\s*<version>9\.1</version>', txt) and 'org.ow2.asm' in txt:
        print('sem_mudanca'); return
    pilha = []
    for m in TAG.finditer(txt):
        fecha, nome = m.group(1) == '/', m.group(2)
        if nome == 'dependencies' and not fecha:
            if not any(p in pilha for p in ('dependencyManagement', 'pluginManagement', 'build', 'plugin', 'profile')):
                fim = m.end()
                novo = txt[:fim] + BLOCO + txt[fim:]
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
