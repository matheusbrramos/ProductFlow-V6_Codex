---
description: Executar pipeline automático
argument-hint: [--auto] [start→end] [--from=stage]
---

# /flow

**Agente:** orchestrator
**Output:** múltiplos artefatos

Modos:
- `/flow` — pipeline com confirmações
- `/flow --auto` — pipeline sem parar
- `/flow research→prd` — pipeline parcial
- `/flow --from=discovery` — retomar de etapa

Verifica estado antes de executar e pula etapas já completas.
