# Observabilidade — MVP 3 (base) + MVP 4 (hierarquia completa)

Pipeline mínimo do assistente da Calmaria Spas (API DeepSeek) instrumentado com Langfuse.

## Pré-requisitos
- Python 3.11+
- Conta Langfuse Cloud e chave da API DeepSeek com saldo

## Como rodar (a partir desta pasta)
```bash
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env            # preencher as chaves (nunca commitar)
python -m src.langfuse_client   # valida a conexão
python -m unittest tests.test_pii_redaction
python pipeline_assistente.py   # 2 chamadas ao modelo
```
O `.env` também pode ficar na pasta acima; ele é encontrado automaticamente.
Se o projeto Langfuse for da região EUA, use `LANGFUSE_BASE_URL=https://us.cloud.langfuse.com`.

## O que esperar no Langfuse
Um trace com `load-dataset`, `preprocessing`, `run-baseline` e `run-improved` (cada um com
`load-prompt`, a generation e o evento `usage`), além de `session_id`, `user_id`, `tags` e `metadata`.
Ver `evidencias/trace-mvp4-descricao.md`.

## O que mudou do MVP 3 para o MVP 4
1. Spans `load-dataset`, `preprocessing` e `load-prompt`
2. Atributos propagados com `propagate_attributes`
3. Dois prompts: `assistente_baseline.md` e `assistente_improved.md` (com catálogo)
4. Dicionário `PROMPT_FILES` e spans `run-<versão>`
5. Redação de e-mail, CPF e telefone
6. Testes da redação

`pipeline_mvp3.py` é a primeira versão do pipeline, que carrega `assistente_calmaria.md`
(`python pipeline_mvp3.py`, 1 chamada).

O custo só aparece se os modelos estiverem cadastrados em **Settings → Models**
(`deepseek-flash` e `deepseek-v4-pro`).

## Problemas comuns
| Sintoma | Verificar |
|---|---|
| Trace não aparece | `langfuse.flush()` e a região em `LANGFUSE_BASE_URL` |
| Generation ausente | import `from langfuse.openai import OpenAI` |
| Custo vazio | cadastro do modelo no projeto |
| Prompt não encontrado | rodar a partir desta pasta; nomes diferenciam maiúsculas |

## Limitações conhecidas
- Sem avaliação automática, limiares ou fallback (MVPs 5–7)
- Nomes e dados de saúde não são redigidos
- O catálogo do `improved` sai das respostas esperadas do dataset

## Atualização posterior aos screenshots
Os traces novos mascaram termos de saúde como `[SAUDE]` (`src/guardrails.py`), e a frase
"com resultados visíveis" saiu do catálogo. As evidências desta pasta são anteriores.
