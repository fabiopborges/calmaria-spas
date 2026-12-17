# Calmaria Spas — Governança, observabilidade e avaliação de IA

Assistente virtual de um spa (fictício), com governança, rastreamento, avaliação automatizada e
plano de evolução do produto. Projeto do curso Especialista de IA N3 (Alura).

| Pasta | Etapa |
|---|---|
| [`01-governanca/`](01-governanca/) | 1. Inventário, política, matriz de riscos e fluxo de aprovação |
| [`02-observabilidade/`](02-observabilidade/) | 2. Traces no Langfuse e versionamento de prompts |
| [`03-avaliacao/`](03-avaliacao/) | 3. Avaliação automatizada, LLM como juiz, fallback e chat local |
| [`04-estrategia/`](04-estrategia/) | 4. Canvas, CSD, persona, rollout e [síntese executiva](04-estrategia/sintese-executiva.md) |

## Stack
| Camada | Tecnologia |
|---|---|
| Linguagem | Python 3.11+ |
| Modelos | DeepSeek: `deepseek-flash` (assistente, intenção, fallback) e `deepseek-v4-pro` (juiz) |
| SDK | `openai` 3.71.0, apontado para a API DeepSeek |
| Observabilidade | Langfuse Cloud, SDK 5.3.0 |
| Dados | `pandas` 3.1.2 e CSV sintético |
| Chat | `http.server` da biblioteca padrão, HTML e JavaScript sem framework |
| Testes | `unittest` |

Não há banco de dados nem serviço implantado: tudo roda localmente e chama as APIs externas.

## Arquitetura

### Chat local (`03-avaliacao/chat.py`)
```mermaid
flowchart LR
    U[Navegador] -->|127.0.0.1:8765| S[chat.py]
    S --> P[Redação de e-mail, CPF e telefone]
    P --> I[Classifica intenção]
    I --> G[Gera resposta<br/>prompt improved + catálogo]
    I -.-> D[(API DeepSeek)]
    G -.-> D
    G --> A[Alertas: reclamação,<br/>saúde, promessa]
    A --> U
    S -.->|trace com saúde mascarada| L[(Langfuse)]
```
O chat não usa o juiz nem o fallback, e os alertas apenas aparecem na tela: não há fila de atendimento.

### Avaliação em lote (`03-avaliacao/avaliacao.py`)
```mermaid
flowchart LR
    C[CSV: 10 perguntas] --> I[Intenção x gabarito]
    I --> G[Resposta<br/>prompt baseline]
    G --> M[simple_score]
    M --> J[Juiz: nota 1 a 5]
    J --> T{nota}
    T -->|2 ou menos| F[Fallback: prompt improved<br/>e novo julgamento]
    T -->|3 ou menos| R[Fila de revisão humana]
    F --> O[outputs/]
    R --> O
    T -->|4 ou 5| O
```
`avaliacao_melhorada.py` avalia o prompt `improved` em uma segunda rodada. O dado de saúde é
enviado ao modelo; a máscara vale para os registros no Langfuse.

## Como rodar o chat

### Antes de começar
- Python 3.11 ou mais (testado na 3.14) e `git`
- Chave da [DeepSeek](https://platform.deepseek.com), com saldo
- Projeto no [Langfuse Cloud](https://langfuse.com) e suas chaves (*Project Settings → API Keys*)

### Passos (Linux ou macOS)
```bash
git clone https://github.com/fabiopborges/calmaria-spas.git
cd calmaria-spas/03-avaliacao
python3 -m venv venv && source venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```
Abra o `.env` e preencha `DEEPSEEK_API_KEY`, `LANGFUSE_SECRET_KEY` e `LANGFUSE_PUBLIC_KEY`.
Ajuste `LANGFUSE_BASE_URL` para a região do seu projeto (EUA: `https://us.cloud.langfuse.com`;
Europa: `https://cloud.langfuse.com`). Nunca faça commit do `.env`.

```bash
python chat.py
```
Abra http://127.0.0.1:8765 e use apenas dados fictícios. Para encerrar, `Ctrl+C`.
Cada mensagem faz duas chamadas pagas ao modelo.

No Windows, ative o ambiente com `venv\Scripts\activate` (não testado).

### Problemas comuns
| Sintoma | Solução |
|---|---|
| `Missing credentials ... OPENAI_API_KEY` ao iniciar | `DEEPSEEK_API_KEY` está vazia ou o `.env` não foi criado |
| `Address already in use` | Use outra porta: `CHAT_PORT=8766 python chat.py` |
| "não foi possível responder" na tela | Veja o erro no terminal (chave, saldo ou rede) |
| Trace não aparece | Confira as chaves e a região do Langfuse |

Para os pipelines e as avaliações, siga o `README.md` de cada pasta.

## Testes
Dentro de `02-observabilidade/` ou `03-avaliacao/`, com o ambiente ativo (não chamam as APIs):
```bash
python -m unittest discover -s tests
```

## Limitações
- Os dados são sintéticos; métricas de clique e conversão são hipóteses a validar.
- O catálogo usado pelo assistente veio das respostas esperadas do dataset.
- O assistente não acessa agenda nem registra pedidos, mesmo que a resposta sugira isso.
