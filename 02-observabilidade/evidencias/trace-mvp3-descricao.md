# Evidência — Verificação do trace no Langfuse (MVP 3)

Dados da interface do Langfuse (região EUA).

## Trace (o do screenshot `trace-mvp3-ui-screenshot.png`)
- **Nome:** assistente-recomendacao-pipeline
- **Data:** 2026-12-16 18:58:47 (GMT-3)
- **Trace ID:** começa com `025f5a551ce90905e6e9827b6e3bb` (cortado na tela)
- **Environment:** default

## Hierarquia
- **span** assistente-recomendacao-pipeline (3,13 s; 545 tokens no total)
  - **generation** generation — `deepseek-flash`, thinking desligado (3,12 s; US$ 0,000377)

A interface arredonda o total do trace para `$0.00`; o valor real aparece na generation.

## Sobre o custo
Os preços foram cadastrados no projeto com os valores de **horário de pico**
(US$ por 1M tokens: `deepseek-flash` 0,30 entrada / 0,006 cache / 1,20 saída;
`deepseek-v4-pro` 1,32 / 0,044 / 3,96). Esta execução foi fora do pico, quando a
DeepSeek cobra metade; o valor do trace superestima o custo real.

## O que essa evidência prova
- [x] Chaves, conexão e gravação do trace funcionam
- [x] `flush()` chamado (o trace chegou)
- [x] Generation registrada automaticamente pelo wrapper
- [x] Tokens, custo e latência registrados

## Limitações (tratadas no MVP 4)
- Sem `session_id`, `user_id`, `tags` ou `metadata`
- Sem spans filhos (`load-dataset`, `preprocessing`, `load-prompt`)
- Sem versionamento de prompt
- Sem catálogo: o assistente não cita preço nem duração
