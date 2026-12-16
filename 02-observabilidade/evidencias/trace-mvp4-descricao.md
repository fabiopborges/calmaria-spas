# Evidência — Trace do MVP 4 no Langfuse

Lido pela API do Langfuse (região EUA).

- **Trace ID:** 2a72c8d4bba121f05aa3f8d13db59636
- **session_id:** mvp4-comparacao-prompts-20261216-190228
- **user_id:** sistema-experimento
- **tags:** assistente-spa, recomendacao, deepseek-flash
- **metadata:** environment=development, version=v1, dataset_path=data/calmaria_interacoes.csv

## Hierarquia
```
assistente-recomendacao-pipeline
├── load-dataset
├── preprocessing          pii_redacted: false (comprimento 56 → 56)
├── run-baseline
│   ├── load-prompt        assistente_baseline.md
│   ├── generation         64 + 201 tokens · US$ 0.000260
│   └── usage (evento)
└── run-improved
    ├── load-prompt        assistente_improved.md
    ├── generation         1084 + 239 tokens · US$ 0.000612
    └── usage (evento)
```

## Observações
- O campo Environment da interface mostra `default`; `development` está no metadata.
- O span `load-dataset` registra a linha do dataset como está. Ele é sintético e sem PII;
  com dados reais, a redação precisa acontecer antes desse registro.
- A redação cobre e-mail, CPF e telefone. Nomes e dados de saúde **não** são redigidos:
  o risco R-DAD-01 fica **parcialmente mitigado** (registrar na matriz de riscos).

## Imagens
- [x] Screenshot `trace-mvp4-ui-screenshot.png` (árvore, custos, user_id e tags)
- [x] `trace-mvp4-metadata.png`: session_id, user_id, environment, version e dataset_path (chave pública coberta)
- [x] `trace-mvp4-preprocessing.png`: entrada, saída e `pii_redacted`
