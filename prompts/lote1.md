Rode o lote `lote1` deste repositório seguindo o `INSTRUCOES_CLAUDE.md` (leia o `CLAUDE.md` primeiro).

- Lote: `lotes/lote1.txt` - 191 bugs ainda não executados de commons-math (88), flink (64) e maven (39), só Maven.
- Use a branch `lote1`. Teste com um bug antes, depois rode o lote inteiro em segundo plano, com um worker por CPU.
- Salve com commit e push durante a execução. Os dados de saída têm que ficar completos no repositório
  (logs, relatórios do Surefire, result.json de cada bug); não substitua dados por resumos.
- Mande uma mensagem de progresso a cada ~40 bugs.
- Estimativa local para comparar: 3,5 a 6 h no meu PC com 2 workers (~50-80 s por bug, de poucas amostras).
- No fim: tabela por projeto, tempo de relógio, bugs/hora, falhas com causa, e se a nuvem compensou.
  Não faça merge na `main`.
