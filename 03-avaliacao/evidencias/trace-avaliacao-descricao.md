# Evidência — Trace da avaliação

- **Trace ID:** 9f5bd5a3128b89062e09f86d453abb1d
- **session_id:** avaliacao-batch-20261216-194137
- **user_id:** sistema-avaliacao · **custo:** US$ 0,015 (preço de pico)

```
assistente-recomendacao-pipeline
├── predict-intent                    (10)  └── classify-intent
├── evaluation-intent                 (10)  score_binary
├── evaluation-{idx}                  (10)
│   ├── generate-answer-{idx}         metadata: simple_score
│   └── judge-answer-{idx}            judge_score, score_value
└── analyze-priority-cases            (depois do loop)
    ├── fallback-regeneration-{id}    (4: ids 1, 2, 7, 8)
    ├── judge-answer-{id}-fallback    (4)
    └── fallback-applied              (4 eventos WARNING)
```

## Screenshots
- [x] `trace-1-intencao.png`: `evaluation-intent` com `score_binary`
- [x] `trace-raiz-metricas.png`: hierarquia e métricas consolidadas
- [x] `trace-evaluation-0.png`: `evaluation-0` com `score_value`
- [x] `trace-2-simple-score.png`: `simple_score` no metadata (chave pública coberta)
- [x] `trace-3-juiz.png`: `judge_score` e `score_value`
- [x] `trace-4-prioridades.png`: `analyze-priority-cases` com os 4 `fallback-applied`
- [x] `trace-5-fallback-regeneracao.png`: pergunta original e nova resposta (id 2)
