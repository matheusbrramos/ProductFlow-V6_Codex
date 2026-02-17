---
name: pf-discovery
description: Discovery contínuo (Teresa Torres OST)
triggers: [discovery, entrevista, ost, oportunidade, jtbd]
requires: .context/empresa.md
output: docs/discovery/*.md
---

## Ações

- **interview [persona]**: Roteiro focado em comportamento real (5-7 perguntas)
- **analyze [dados]**: Extrair padrões, JTBD, friction points
- **ost [outcome]**: Construir Opportunity Solution Tree
- **synthesize**: Consolidar em documento único

## Execução

1. `python scripts/pf_new_doc.py --type discovery --name "<tema>"`
2. Executar ação solicitada
3. Estruturar: Outcome → Oportunidades → Soluções → Experimentos
4. `python scripts/pf_status.py`

## OST Model

```
Outcome (métrica)
└─ Oportunidade (dor/necessidade)
   └─ Solução (ideia)
      └─ Experimento (validação)
```

## Chat Output

```
✓ docs/discovery/[tema]-YYYY-MM-DD.md
- Outcome: [métrica]
- N oportunidades (OST)
- Prioritária: [opp]
→ /prd
```
