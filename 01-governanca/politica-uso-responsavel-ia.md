# Política de Uso Responsável de Inteligência Artificial — Calmaria Spas

Versão 1.0 · Situação: proposta para aprovação da diretoria

## (a) Objetivo

**Por quê.** A Calmaria já conversa com clientes por um assistente virtual e quer usar IA para recomendar pacotes, ler avaliações e ajustar preços. Essas soluções podem melhorar o atendimento, mas também informar um preço errado, inventar um serviço ou expor um dado de saúde. Quem confia o próprio bem-estar ao spa precisa poder confiar na tecnologia que ele usa.

**Como.** Esta política define o que pode e o que não pode, quem responde por cada solução e como uma ideia nova é aprovada. Ela existe para permitir inovar com os riscos conhecidos, não para impedir o uso de IA.

## (b) Escopo

**Por quê.** Uma regra que vale só para alguns sistemas deixa brechas.

**Como.** A política se aplica a toda solução de IA em produção, em piloto ou planejada que use dados de clientes ou funcionários, converse com pessoas ou influencie decisões sobre elas. Vale para todas as áreas, unidades, parceiros e fornecedores, inclusive ferramentas de IA prontas contratadas de terceiros.

Fica fora o uso pessoal de ferramentas para tarefas sem dados da empresa ou de clientes, como revisar um texto genérico. Se houver qualquer dado de cliente, a política se aplica.

As soluções conhecidas estão registradas no Inventário de Soluções de IA. Solução que não está no inventário não pode ser usada.

## (c) Princípios norteadores

### Transparência
**O que é:** a pessoa sabe quando está falando com uma IA e o que ela não faz.

**Por quê:** ninguém deve achar que recebeu orientação de um profissional quando foi um programa.

**Como:** o assistente deve se identificar como virtual. Recomendações geradas por IA devem levar o aviso "Sugestão personalizada por IA". Quando não consegue agendar ou cancelar, deve dizer isso com clareza.

### Equidade
**O que é:** clientes em situações semelhantes recebem tratamento semelhante.

**Por quê:** um modelo aprende com o passado e pode repetir preferências injustas, por exemplo oferecer menos opções a um cliente novo.

**Como:** os resultados são comparados por perfil (novo, recorrente, VIP). Não se usa dado de saúde, gênero ou idade para variar preço.

### Accountability (responsabilidade)
**O que é:** toda solução tem uma pessoa dona, que responde por ela.

**Por quê:** quando algo dá errado, "foi o sistema" não é resposta.

**Como:** o inventário registra o dono de cada solução. Decisões do comitê ficam em ata. As respostas do assistente devem ficar registradas para auditoria.

### Privacidade
**O que é:** usar o mínimo de dados necessário e proteger o que for usado.

**Por quê:** alergias, gestação e dores são dados sensíveis pela LGPD.

**Como:** e-mail, CPF e telefone são apagados antes do registro. Testes usam dados fictícios. Dados reais só vão a fornecedores externos depois de parecer jurídico e de Segurança de Dados.

## (d) Diretrizes de uso aceitável

**Por quê.** Quem está na unidade precisa decidir no dia a dia sem consultar a área técnica.

**Como.** Siga as listas abaixo. Na dúvida, trate como "não pode" e pergunte ao IA Champion.

**Pode**
1. Usar IA para sugerir tratamentos a partir do catálogo oficial.
2. Responder dúvidas sobre como funcionam os serviços.
3. Personalizar ofertas com histórico de agendamentos, com aviso ao cliente.
4. Analisar avaliações para encontrar pontos de melhoria.
5. Ajudar a equipe a priorizar atendimentos que precisam de atenção.

**Não pode**
1. Fazer promessas médicas, como "cura" ou "garante resultado".
2. Inventar serviços, preços, horários ou políticas.
3. Confirmar agendamento ou cancelamento sem que um sistema ou uma pessoa o tenha feito.
4. Expor dado de saúde ou de um cliente a outra pessoa.
5. Variar preço com base em dado de saúde, gênero ou idade.
6. Deixar uma reclamação sem acompanhamento de uma pessoa.
7. Enviar dados reais de clientes a ferramentas de IA não aprovadas.

## (e) Processo de aprovação de novas soluções

**Por quê.** É mais barato descobrir um problema antes de colocar a solução na frente do cliente.

**Como.** Toda solução nova, ou mudança relevante em uma existente, passa por quatro etapas:

1. **Proposta.** A área descreve o problema em uma página e preenche a documentação mínima: objetivo, dados, qualidade e riscos.
2. **Avaliação.** O Comitê de IA analisa. A Segurança de Dados participa sempre; se houver dado de saúde, o parecer dela é obrigatório antes da votação.
3. **Aprovação.** O comitê aprova, aprova com condições ou devolve com justificativa. A solução entra no inventário como piloto.
4. **Monitoramento.** A Equipe de Dados acompanha qualidade, custo e incidentes. Problemas graves levam a solução de volta ao comitê.

O desenho completo está no Fluxograma de Aprovação.

## (f) Papéis e responsabilidades

**Por quê.** Sem nomes para cada tarefa, ela não é feita.

**Como.**

| Papel | Responsabilidades |
|---|---|
| IA Champion | Ponto de contato das áreas; ajuda a escrever propostas; relata ao comitê, sem voto |
| Área demandante | Define o problema e a métrica de sucesso; é dona da solução |
| Equipe de Dados | Constrói e testa; monitora qualidade e custo; corrige falhas |
| Área de Governança | Mantém esta política e o inventário; coordena o comitê; revisa riscos |
| Segurança de Dados | Avalia o uso de dados e a LGPD; pode barrar uso de dado sensível |
| Jurídico | Avalia contratos, fornecedores e obrigações legais |
| Comitê de IA | Governança, Segurança de Dados, Jurídico, Produto e Dados; decide as aprovações |

**Quem faz o quê** (R executa, A responde pelo resultado, C é consultado, I é informado)

| Atividade | Área dona | Champion | Dados | Governança | Segurança | Jurídico |
|---|---|---|---|---|---|---|
| Escrever a proposta | A/R | R | C | I | C | I |
| Avaliar e aprovar | C | C | C | A/R | R | R |
| Monitorar a solução | A | I | R | C | C | I |
| Tratar incidente | C | I | R | A | R | C |

## Descumprimento e revisão

Uma solução usada fora desta política é suspensa até ser avaliada. A política é revista a cada seis meses, ou antes em caso de incidente grave ou mudança na lei.
