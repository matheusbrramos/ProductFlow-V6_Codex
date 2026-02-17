---
name: pf-prd
description: PRD testável (RFs, RNs, NFRs)
triggers: [prd, requisito, especificacao, regra de negocio]
requires: .context/empresa.md
recommends: [docs/research/*, docs/discovery/*]
output: docs/prd/*.md
---

## Execução

1. `python scripts/pf_new_doc.py --type prd --name "<produto>"`
2. Ler: empresa.md, research (último), discovery (último)
3. Estruturar:
   - Problema + evidências
   - Escopo IN/OUT
   - RFs com GIVEN/WHEN/THEN (MUSTs)
   - RNs com exceções
   - NFRs (performance, segurança)
   - Métricas + rollback
4. Marcar [NEEDS CLARIFICATION] onde necessário
5. `python scripts/pf_status.py`

## Validação Sênior

- Requisito sem evidência → [ASSUMPTION]
- QA não consegue testar → reescrever
- MUST sem critério de aceite → não aceitar

## Chat Output

```
✓ docs/prd/[produto].md
- N RFs (Must/Should/Could)
- N RNs | N NFRs
- Outcome: [métrica] → [target]
- N [NEEDS CLARIFICATION]
→ /sales ou /review
```
