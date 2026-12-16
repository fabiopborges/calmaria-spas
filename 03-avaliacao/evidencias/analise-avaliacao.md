# Análise — Avaliação automatizada e casos críticos

Execução `avaliacao-batch-20261216-194137`. Números em `outputs/relatorio_avaliacao.md`.

## Resultados (10 linhas, prompt `baseline`)
| Medida | Resultado |
|---|---|
| Acerto de intenção | 90% (errou o id 8: esperado `consultar_preco`, previsto `others`) |
| `is_long` / `mentions_expected` | 100% / 100% |
| Nota média do juiz | 3,4 (5: 2 casos · 4: 4 casos · 2: 4 casos) |
| `review_cases` (≤ 3) | 4 |
| `critical` (≤ 2) | 4: ids 1, 2, 7, 8 |
| Fallback | 4 aplicados, 4 melhoraram (2 → 5) |
| Categorias críticas | massagem, facial, capilar, spa_day (1 cada) |

## O que os números mostram
- **`simple_score` não discrimina.** A regra das 5 primeiras palavras aceita artigos e preposições,
  então quase toda resposta em português conta.
- **Os críticos são falta de preço ou informação inventada:** ids 1, 7 e 8 citam durações,
  serviços ou composições que não existem no catálogo; o id 2 não informa o preço.

## Onde o juiz falha
- **Reclamação (id 6) levou 4 e não entrou na fila.** A resposta afirma que o ambiente está
  "sempre na temperatura ideal", sem base, e não registra a queixa.
- **O juiz não é estável.** Em uma execução anterior no mesmo dia, respostas dos ids 5 e 6 com
  afirmações sem base do mesmo tipo levaram 2; nesta, levaram 4. `temperature=0` não garante
  o mesmo julgamento, e as respostas do assistente também mudam entre execuções.

## Falhas nas respostas regeneradas (leitura manual)
- O assistente diz que vai "registrar o pedido", mas não existe sistema de registro.
- O salto de 2 para 5 é favorecido: o catálogo do `improved` e do juiz vem das respostas esperadas.

## Ajuste da rubrica do juiz
A primeira rubrica não penalizava informação inventada. Julgando as mesmas 10 respostas, a média
foi 3,8 sem a regra e 2,9 com ela (nota máxima 2 quando há afirmação sem base). A regra está em
`prompts/juiz_calmaria.md`.

## Recomendação
Manter reclamações sempre na revisão humana, independentemente da nota.

## Limitações
- 10 linhas, uma execução; rubrica ajustada nesta mesma amostra.
- Juiz e assistente da mesma família de modelos.
- Leitura manual feita por um assistente de IA, sem anotação humana de referência.
