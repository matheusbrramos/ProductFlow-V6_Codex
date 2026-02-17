---
name: pf-setup
description: Contexto empresa/projeto
triggers: [setup, contexto, empresa]
output: .context/empresa.md
---

## Execução

1. `python scripts/pf_new_doc.py --type context --company "<empresa>"`
2. Coletar (máx 7 perguntas): empresa, segmento, projeto, problema, objetivo, métricas, restrições
3. Preencher arquivo, marcar [ASSUMPTION] e [PLACEHOLDER]
4. `python scripts/pf_status.py`

## Validação Sênior

- Problema é real ou sintoma?
- Métricas são leading ou lagging?
- Stakeholders ocultos?

## Chat Output

```
✓ .context/empresa.md
- Empresa: [X] | Projeto: [Y]
- Objetivo: [métrica] de [A] → [B]
- N [ASSUMPTION]
→ /research ou /discovery
```
