# Avaliação automatizada e priorização de casos críticos (etapa 3)

## Como rodar (a partir desta pasta)
```bash
python3 -m venv venv && source venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env    # ou manter o .env na pasta acima
python -m unittest tests.test_simple_score tests.test_judge_parser tests.test_thresholds
python avaliacao.py     # cerca de 38 chamadas ao modelo
python avaliacao_melhorada.py  # segunda rodada, cerca de 165 chamadas
```

## O que o script faz
Para cada uma das 10 linhas de `data/amostra_10.csv`:
1. classifica a intenção e compara com o gabarito (`predict-intent`, `evaluation-intent`);
2. gera a resposta e calcula o `simple_score` (`generate-answer-{idx}`);
3. envia ao juiz, nota de 1 a 5 (`judge-answer-{idx}`); falha de parsing vira `score=0` com
   nível ERROR, fica fora da média e vai para revisão humana.

Depois do loop, `analyze-priority-cases` separa `review_cases` (≤ 3) e `critical` (≤ 2),
regenera os críticos com o prompt `improved`, julga de novo e conta severidades e categorias
com `Counter`.

`data/amostra_10.csv` são as 10 primeiras linhas do dataset e cobrem as 6 intenções.

## Arquivos
| Caminho | Conteúdo |
|---|---|
| `prompts/` | classificador, juiz e as duas versões do assistente |
| `outputs/` | resultados por linha, fila de revisão e `relatorio_avaliacao.md` |
| `evidencias/` | análise, descrição do trace e screenshots |

Uma nova execução sobrescreve `outputs/`; a análise se refere à execução indicada nela.

## Segunda rodada e controles
`avaliacao_melhorada.py` avalia o prompt `improved` na amostra (3 vezes) e em perguntas fora do
catálogo, sem alterar a primeira rodada. Saídas: `outputs/melhorada_*`.
`src/guardrails.py` marca termos de promessa e dados de saúde para revisão humana e mascara os
termos de saúde nos traces (o modelo recebe o texto normalmente).

A frase "com resultados visíveis" foi retirada do catálogo depois da primeira rodada.

## Chat local (demonstração)
`python chat.py` abre uma tela em http://127.0.0.1:8765 com o prompt `improved`, os alertas de
revisão humana e o link do trace. Só responde neste computador; use dados fictícios.
O assistente não acessa agenda nem registra pedidos, mesmo que a resposta sugira isso.

## Modelos
`deepseek-flash` (assistente e classificador) e `deepseek-v4-pro` (juiz), pela API compatível com
o SDK `openai`, no lugar dos modelos OpenAI citados no enunciado.
