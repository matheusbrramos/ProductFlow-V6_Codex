---
description: ProductFlow v6 - Sistema de PM com skills modulares
---

# ProductFlow v6

Sistema de skills modulares para Product Management. Qualidade de especialista sênior com economia máxima de tokens.

## Comandos

| Comando | Skill | Output |
|---------|-------|--------|
| `/setup <empresa>` | `$pf-setup` | `.context/empresa.md` |
| `/research <tema>` | `$pf-research` | `docs/research/` |
| `/discovery <ação>` | `$pf-discovery` | `docs/discovery/` |
| `/prd <produto>` | `$pf-prd` | `docs/prd/` |
| `/sales [tipo]` | `$pf-sales` | `docs/sales/` |
| `/review [modo]` | `$pf-review` | `docs/reviews/` |
| `/flow [--auto]` | orchestrator | pipeline completo |
| `/status` | script | `.productflow/status.md` |

## Quick Start

```bash
/setup q2ingressos.com.br
/research "mercado de ingressos online"
/discovery ost "aumentar conversão checkout"
/prd "Revenda de Ingressos"
/sales one-pager
/review ready
```

## Pipeline Automático

```bash
/flow --auto          # Executa tudo sem parar
/flow research→prd    # Executa apenas research→discovery→prd
/flow --from=discovery # Retoma de discovery
```

## Scripts Úteis

```bash
python scripts/pf_status.py          # Gera status
python scripts/pf_new_doc.py --help  # Ver opções
```

## Princípios

1. **Output em arquivo** — Chat recebe só caminho + resumo
2. **Templates em arquivo** — Nunca replicar no contexto
3. **Metodologias reais** — Teresa Torres, Marty Cagan, MECE
4. **Qualidade sênior** — Questionar, identificar riscos, propor alternativas
