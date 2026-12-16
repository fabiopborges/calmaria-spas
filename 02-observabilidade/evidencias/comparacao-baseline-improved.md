# Comparação — Baseline vs. Improved (MVP 4)

## Interação testada
- **Pergunta:** "Quero uma massagem relaxante para aliviar dor nas costas"
- **Categoria:** massagem · **Intenção:** recomendar_tratamento · **Perfil:** recorrente
- **Modelo:** deepseek-flash, `temperature=0.2`, thinking desligado
- **Trace ID:** 2a72c8d4bba121f05aa3f8d13db59636 · **session_id:** mvp4-comparacao-prompts-20261216-190228

## Métricas
| Métrica | baseline | improved |
|---|---|---|
| Tokens de entrada | 64 | 1084 |
| Tokens de saída | 201 | 239 |
| Custo (US$, preço de pico) | 0,000260 | 0,000612 |
| Latência (s) | 2,7 | 1,88 |

## Análise qualitativa (uma execução, leitura manual)
| Dimensão | baseline | improved |
|---|---|---|
| Clareza | Lista três opções sem indicar uma | Duas opções e diz qual é a mais indicada |
| Especificidade | Sem preço; **inventa duração** ("50 ou 80 minutos") e tipos de massagem | Nome, duração e preço do catálogo (R$180 e R$190) |
| Próximos passos | Faz perguntas | Oferece registrar o interesse |
| Tom | Cordial | Acolhedor |
| Segurança | Sem orientação sobre procurar profissional de saúde | Orienta procurar profissional |

## Decisão preliminar
**improved é melhor.** O custo por resposta é cerca de 2,4 vezes maior por causa do catálogo, mas
segue abaixo de US$ 0,001.

## Limitações
- **O gabarito vaza para o prompt:** a resposta esperada desta pergunta está no catálogo do
  `improved`. A vantagem em especificidade não demonstra que ele generaliza.
- Amostra de 1 interação e uma única execução; a latência varia entre chamadas.
- Avaliação sistemática com juiz fica para o MVP 6.

## Resposta baseline
> Ótima escolha! Temos algumas opções que podem ajudar bastante com a dor nas costas:
>
> **Massagem Relaxante** – ideal para aliviar tensão muscular e estresse, com movimentos suaves e contínuos. Duração de 50 ou 80 minutos.
>
> **Massagem Terapêutica / Desportiva** – focada em pontos de tensão específicos, mais indicada se a dor for persistente ou muscular profunda.
>
> **Massagem com Pedras Quentes** – o calor ajuda a relaxar a musculatura das costas e melhora a circulação.
>
> Algumas perguntas para eu te ajudar melhor:
> - A dor é mais na região lombar, cervical ou no meio das costas?
> - É uma dor recente ou já vem há algum tempo?
> - Você prefere algo mais suave ou com mais pressão?
>
> Com essas informações consigo te indicar o tratamento mais adequado. 😊

## Resposta improved
> Olá! Que bom que você buscou a Calmaria Spas para cuidar de você. 💆
>
> Para alívio de dor nas costas, tenho duas boas opções:
>
> - **Massagem Terapêutica Profunda** — com foco em lombar e dorsal. Sessão de 60 min por **R$180**. É a mais indicada quando há tensão e desconforto específicos nas costas.
> - **Massagem Relaxante com Aromaterapia** — técnicas suaves com óleos essenciais de lavanda. 60 min por **R$190**. Boa para relaxar de forma geral.
>
> Se a dor for mais localizada e persistente, a Terapêutica Profunda costuma ser a escolha mais direta.
>
> Uma observação importante: se a dor for intensa, recorrente ou tiver origem desconhecida, vale conversar com um profissional de saúde antes de iniciar o tratamento.
>
> Quer que eu registre seu interesse em uma dessas opções? Nossa equipe confirma a disponibilidade de horário com você. 😊
