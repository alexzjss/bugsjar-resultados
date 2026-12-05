# Bugs.jar — resultados consolidados

Conjunto de resultados do benchmark [Bugs.jar](https://github.com/bugs-dot-jar/bugs-dot-jar): **1.158 bugs**, distribuídos por **8 projetos**, analisados com quatro ferramentas — Maven, Jaguar 1, Jaguar 2 e o fork c3nt4ur1 (matriz).

## Consolidação final

A validação pelo conteúdo dos arquivos confirma saídas válidas para **1.158 de 1.158 bugs em cada ferramenta**.

| Ferramenta | Saídas válidas | Cobertura |
|---|---:|---:|
| Maven | 1.158 | 100% |
| Jaguar 1 | 1.158 | 100% |
| Jaguar 2 | 1.158 | 100% |
| Fork c3nt4ur1 (matriz) | 1.158 | 100% |

| Projeto | Bugs | Resultado por ferramenta |
|---|---:|---|
| accumulo | 98 | 98/98 válidos |
| camel | 147 | 147/147 válidos |
| commons-math | 147 | 147/147 válidos |
| flink | 70 | 70/70 válidos |
| jackrabbit-oak | 278 | 278/278 válidos |
| logging-log4j2 | 81 | 81/81 válidos |
| maven | 48 | 48/48 válidos |
| wicket | 289 | 289/289 válidos |
| **Total** | **1.158** | **1.158/1.158 em cada ferramenta** |

## Dados

- [Planilha consolidada](resultados/resultados_ferramentas.xlsx): resultados das quatro ferramentas por bug.
- [Validação dos formatos e conteúdos](dados/validacao_formatos.csv): estado das saídas de cada ferramenta.
- [Estado consolidado dos bugs](dados/estado_bugs.csv) e [catálogo](dados/catalogo_bugs.jsonl).
- Os arquivos completos das execuções estão organizados em [`resultados/`](resultados/).
- [Relatório de fechamento](resultados/nuvem/correcao_CONSOLIDADO.md): histórico da consolidação e detalhes das correções.

A validade indica que a saída foi produzida e passou pela validação de formato e conteúdo; não significa que todos os testes passam — alguns falham por serem parte do bug estudado. Quatro matrizes do fork para LOG4J2 (143, 310, 398 e 492) são parciais por timeout. OAK-1789, OAK-2047 (duas variantes), LOG4J2-410 e LOG4J2-793 tiveram alterações na cópia de trabalho da execução; os detalhes estão no relatório de fechamento.