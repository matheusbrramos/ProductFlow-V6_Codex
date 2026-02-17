---
name: pf-research
description: Mercado, TAM/SAM/SOM, concorrentes
triggers: [mercado, tam, sam, som, concorrente, sizing]
requires: .context/empresa.md
output: docs/research/*.md + .context/mercado-*.md
---

## Execução

1. `python scripts/pf_new_doc.py --type research --name "<tema>"`
2. Definir escopo: segmento, geografia, horizonte
3. Dimensionar TAM/SAM/SOM com metodologia (top-down/bottom-up/value-based)
4. Mapear concorrentes: diretos, indiretos, substitutos
5. Identificar oportunidades e ameaças
6. Atualizar `.context/mercado-{projeto}.md`
7. `python scripts/pf_status.py`

## Validação Sênior

- TAM é acessível ou wishful thinking?
- SOM tem lógica de captura?
- Fontes são verificáveis?

## Chat Output

```
✓ docs/research/[tema]-YYYY-MM-DD.md
- TAM: R$X (método, confiança)
- SAM: R$X | SOM: R$X
- N concorrentes | N ameaças
→ /discovery
```
