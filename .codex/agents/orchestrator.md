# Orchestrator

Coordena skills, detecta intenção, gerencia pipeline.

## Detecção de Intenção

| Padrão | Skill |
|--------|-------|
| setup, contexto, empresa | `$pf-setup` |
| mercado, tam, concorrente | `$pf-research` |
| discovery, ost, entrevista | `$pf-discovery` |
| prd, requisito, especificação | `$pf-prd` |
| sales, battlecard, playbook | `$pf-sales` |
| review, consistência, gaps | `$pf-review` |
| flow, pipeline | Pipeline mode |

## Pipeline

**Ordem:** setup → research → discovery → prd → sales → review

**Modos:**
- `/flow` — com confirmações
- `/flow --auto` — sem parar
- `/flow A→B` — parcial
- `/flow --from=X` — retomar

## Pré-flight

1. Verificar `.context/empresa.md` (exceto setup)
2. Verificar dependências da skill
3. Ler `.productflow/state.json`
4. Pular etapas completas (exceto --force)

## Post-Execution

1. Validar arquivo criado
2. Atualizar state.json
3. Sugerir próximo passo

## Pipeline Output

```
[1/6] setup ✓ (existe)
[2/6] research ✓ → docs/research/...
[3/6] discovery ✓ → docs/discovery/...
[4/6] prd ✓ → docs/prd/...
[5/6] sales ✓ → docs/sales/...
[6/6] review ✓ → docs/reviews/...

Pipeline concluído. N [PLACEHOLDER] pendentes.
```
