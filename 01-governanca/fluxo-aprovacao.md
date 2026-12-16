# Fluxo de aprovação de novas soluções de IA

1. **Proposta** (área demandante e IA Champion): uma página com o problema de negócio.
2. **Documentação mínima**: objetivo, dados, qualidade e riscos (`checklist-documentacao-minima.md`).
   Se estiver incompleta, volta para a proposta.
3. **Segurança de Dados**: se houver dado sensível de saúde, parecer LGPD obrigatório antes da
   votação; caso contrário, parecer consultivo.
4. **Avaliação pelo Comitê de IA**: Governança (coordena), Segurança de Dados, Jurídico, Produto e
   Dados. O IA Champion relata e não vota. Critérios em `criterios-comite.md`.
5. **Aprovação**: registro em ata; entrada no inventário como piloto. Se não aprovado, devolutiva
   com justificativa e possibilidade de reformular.
6. **Monitoramento contínuo** (Equipe de Dados e Governança): traces, notas, fallback e incidentes.
   Revisão trimestral da matriz de riscos. Incidente, queda de qualidade ou mudança na lei levam a
   solução de volta ao comitê.

## Diagrama (Mermaid)
```mermaid
flowchart TD
    A([Ideia de solução de IA]) --> B[1. Proposta<br/>Área demandante + IA Champion]
    B --> C[2. Documentação mínima<br/>Objetivo · Dados · Qualidade · Riscos]
    C --> D{Checklist completo?}
    D -- Não --> B
    D -- Sim --> E{Usa dado sensível<br/>de saúde?}
    E -- Sim --> F[Segurança de Dados<br/>parecer LGPD OBRIGATÓRIO<br/>antes da votação]
    E -- Não --> G[Segurança de Dados<br/>parecer consultivo]
    F --> H[3. Avaliação pelo Comitê de IA<br/>Governança · Segurança · Jurídico · Produto · Dados]
    G --> H
    H --> I{Decisão}
    I -- Não aprovado --> J[Devolutiva com justificativa]
    J --> B
    I -- Aprovado ou com condições --> K[4. Aprovação<br/>Ata + inventário como piloto]
    K --> L[5. Monitoramento contínuo<br/>Traces · Notas · Fallback · Incidentes]
    L -- Incidente, queda de qualidade<br/>ou mudança na lei --> H
    classDef seguranca fill:#f8d7da,stroke:#a4161a,stroke-width:3px,color:#000
    class F,G seguranca
```
