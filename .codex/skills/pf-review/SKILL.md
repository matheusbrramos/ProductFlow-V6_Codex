---
name: pf-review
description: Qualidade e consistência cross-docs
triggers: [review, revisar, consistencia, qualidade, gaps, ready]
output: docs/reviews/*.md
---

## Modos

- **[arquivo]**: Revisão completa de artefato
- **consistency**: Alinhamento cross-docs
- **gaps**: Listar [PLACEHOLDER], [NEEDS CLARIFICATION]
- **ready**: Checklist pré-aprovação

## Execução

1. `python scripts/pf_new_doc.py --type review --name "<artefato>"`
2. Aplicar matriz: Completude, Clareza, Evidência, Consistência, Acionabilidade
3. Classificar issues: Crítico/Importante/Sugestão
4. Verificar consistência entre docs
5. `python scripts/pf_status.py`

## Matriz (Score /25)

| Critério | Peso |
|----------|------|
| Completude | 25% |
| Clareza | 20% |
| Evidência | 25% |
| Consistência | 20% |
| Acionabilidade | 10% |

## Chat Output

```
✓ docs/reviews/[artefato]-review.md
- Score: X/25 | Status: [Aprovado/Ressalvas/Correções]
- N críticos | N importantes
- Consistência: OK/Conflito
→ Corrigir ou aprovar
```
