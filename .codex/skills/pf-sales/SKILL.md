---
name: pf-sales
description: Materiais de sales enablement
triggers: [sales, comercial, battlecard, playbook, one-pager]
requires: docs/prd/*.md
output: docs/sales/*.md
---

## Tipos

- **one-pager**: Visão geral (SDR/AE)
- **battlecard**: vs Concorrente (AE)
- **playbook**: Processo de venda
- **talk-track**: Script de conversa

## Execução

1. `python scripts/pf_new_doc.py --type sales --name "<tipo>-<produto>"`
2. Extrair de PRD: ICP, proposta de valor, diferenciais
3. Criar material seguindo template
4. Marcar [PLACEHOLDER] para dados faltantes
5. Versionar v1.0
6. `python scripts/pf_status.py`

## Regras

- Nunca inventar dados/preços/SLAs
- Consistente com PRD (não prometer mais)

## Chat Output

```
✓ docs/sales/[tipo]-[produto].md
- Tipo: [X] | Público: [Y]
- N benefícios | N objeções
- N [PLACEHOLDER]
→ /review
```
