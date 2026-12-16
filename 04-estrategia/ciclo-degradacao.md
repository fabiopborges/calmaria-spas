# Ciclo de ação para degradação e conexão com a governança

## Quando começa
- Clique ou conversão mais de 10% abaixo do baseline
- Fallback acima de 30% dos pedidos
- Mais de 10% das respostas avaliadas como críticas (nota 2 ou menor)
- Reclamação confirmada ou incidente de privacidade (imediato)

## Etapas

1. Fallback (imediato): mostrar os mais populares no lugar da sugestão com baixa confiança. Responsável: Equipe de Dados.

2. Coleta de dados novos (1 semana): reunir casos ruins, feedback e categorias afetadas, sem dado pessoal desnecessário. Responsável: Equipe de Dados.

3. Ajuste (1 a 2 semanas): corrigir a causa (dados, regras, prompt ou modelo). Responsável: Equipe de Dados e Produto.

4. Shadow mode (1 a 2 semanas): rodar a versão ajustada sem mostrar ao cliente. Responsável: Equipe de Dados.

5. Teste A/B (2 a 4 semanas): comparar com a versão atual e decidir. Responsável: Produto.

6. Rollout gradual: 1%, 5%, 10%, 20% e 100%, com os critérios do plano. Responsável: Produto e Dados.

## Como o monitoramento alimenta a governança

- Auditoria: os traces do Langfuse mostram pergunta, resposta, prompt, nota e custo de cada interação avaliada.
- Conformidade: a nota do juiz e sua justificativa indicam se as respostas seguem a política.
- Controle de risco: nota 2 ou menor aciona o fallback; reclamações vão sempre para uma pessoa.
- Revisão de risco: eventos fallback-applied e incidentes levam a matriz de riscos de volta ao comitê.

O que existe hoje é a avaliação em lote do assistente. O monitoramento da recomendação ainda será construído.
