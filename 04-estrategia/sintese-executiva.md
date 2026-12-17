# Síntese Executiva — IA na Calmaria Spas

A Calmaria já usa IA para atender clientes, mas não tinha como saber se atende bem. Este projeto criou regras, passou a registrar e avaliar as respostas e propõe o próximo passo: recomendar pacotes para cada cliente. Pedimos à diretoria a aprovação das regras e da medição inicial.

## (a) Diagnóstico

A base de testes tem 50 interações fictícias; 7 são reclamações e 10 pedem recomendação. Avaliamos 10 delas com o assistente em sua instrução mais simples:

- Entendeu a intenção do cliente em 9 de 10.
- A nota média de qualidade, dada por um segundo modelo, foi 3,4 de 5.
- 4 respostas foram críticas: não informaram o preço ou inventaram durações e serviços.

Regeneradas com a instrução melhorada e o catálogo, as 4 passaram de nota 2 para 5. O ganho é favorecido, porque o catálogo saiu das próprias respostas esperadas. E o avaliador falha: uma reclamação mal tratada recebeu nota 4.

## (b) Governança

Para que esses erros tenham dono, criamos uma política de uso responsável (transparência, equidade, responsabilidade e privacidade), um inventário de 4 soluções, uma matriz com 10 riscos e um fluxo de aprovação em que Segurança de Dados opina antes da decisão sempre que houver dado de saúde.

## (c) Observabilidade

Para cumprir a política, é preciso ver o que o assistente faz. Cada interação testada agora registra pergunta, resposta, versão da instrução, custo e tempo (em geral 1 a 3 segundos e menos de US$ 0,001). E-mail, CPF e telefone são apagados antes do envio; termos de saúde conhecidos são ocultados nos registros; nomes ainda não. O assistente usa modelos DeepSeek no lugar dos modelos OpenAI sugeridos, com o mesmo kit de programação.

## (d) Avaliação e casos críticos

Com os registros, a avaliação passou a ser automática: cada resposta recebe nota; 3 ou menos vai para revisão; 2 ou menos é gerada de novo. Foram 4 casos críticos, um em cada categoria (massagem, facial, cabelo e spa day). Na segunda rodada, com a instrução melhorada em todas as perguntas, a nota média foi 4,8 nas 10 da amostra (3 vezes cada) e 4,7 em 25 perguntas fora do catálogo, com 1 resposta crítica em cada grupo. Na amostra o ganho é favorecido pelo catálogo; fora dela, as perguntas não envolvem preço. Na nova rodada, reclamações e mensagens com dado de saúde já vão para uma pessoa, qualquer que seja a nota.

## (e) Evolução do produto

Propomos recomendar pacotes com base no histórico e nas preferências, combinando o que clientes parecidos escolhem com o que o próprio cliente faz. O público principal é o cliente recorrente; quem é novo vê os mais populares. A sugestão leva o selo "Sugestão personalizada por IA" e pode ser recusada ou desligada.

O lançamento começa com 2 semanas em paralelo, sem aparecer ao cliente, e avança para 1%, 5%, 10%, 20% e 100%, só quando os critérios forem cumpridos. A avaliação descrita acima é a base para detectar degradação e voltar atrás.

## (f) North Star Metric e indicadores

Métrica principal: recomendações que viram agendamento. Ela se liga à receita (agendamentos a mais), à retenção (recompra) e à satisfação (NPS). Não há medição hoje; a meta de 5% em 3 meses é uma hipótese.

## Decisões pedidas

1. Aprovar a política e a matriz de riscos.
2. Autorizar a medição de cliques e conversão da vitrine.
3. Pedir parecer jurídico sobre dados de saúde e fornecedor externo antes de usar dados reais.

## Limites deste estudo

Dados fictícios e amostra pequena. A persona e as suposições não foram validadas com clientes.
