# ProductFlow v6

Sistema de **skills modulares** para Product Management, otimizado para Claude Codex.

## O que mudou da v5 / Optimized → v6

| Aspecto | Optimized | V5 | **V6** |
|---------|-----------|-----|--------|
| Agentes | 6 (redundantes) | 1 | **1** |
| Skills | 8 | 6 | **6** |
| Templates | Separados | Inline | **Separados** |
| Scripts | ✅ Python | ❌ | **✅ Python** |
| Metodologias | Básicas | Avançadas | **Avançadas** |
| Formato SKILL.md | ✅ | ❌ | **✅** |
| Estado persistente | ✅ | Parcial | **✅** |
| Regras repetidas | ❌ (em cada skill) | ❌ | **✅ (só AGENTS.md)** |

### Economia de Tokens

| Cenário | Optimized | V5 | **V6** | Economia |
|---------|-----------|-----|--------|----------|
| Skill individual | ~400 | ~450 | **~180** | **55-60%** |
| Pipeline completo | ~5,000 | ~3,200 | **~1,500** | **53-70%** |

## Instalação

```bash
# Copiar para seu projeto
cp -r ProductFlow-v6/.codex /seu/projeto/
cp -r ProductFlow-v6/docs/templates /seu/projeto/docs/
cp -r ProductFlow-v6/scripts /seu/projeto/
cp ProductFlow-v6/AGENTS.md /seu/projeto/
```

## Estrutura

```
.codex/
  agents/
    orchestrator.md      # Coordena skills e pipeline
  skills/
    pf-setup/SKILL.md    # Contexto empresa (~150 tokens)
    pf-research/SKILL.md # Mercado/TAM (~180 tokens)
    pf-discovery/SKILL.md # Teresa Torres OST (~200 tokens)
    pf-prd/SKILL.md      # Requisitos (~220 tokens)
    pf-sales/SKILL.md    # Enablement (~180 tokens)
    pf-review/SKILL.md   # Qualidade (~160 tokens)
  commands/              # Entry points (referências)
docs/
  templates/             # Templates separados (economia)
scripts/
  pf_new_doc.py         # Criar arquivos
  pf_status.py          # Gerar status
.context/               # Contexto persistente
.productflow/           # Estado (JSON + MD)
AGENTS.md               # Regras globais (centralizadas)
```

## Fluxo Típico

### Manual
```bash
/setup q2ingressos.com.br
/research "mercado de ingressos online"
/discovery ost "aumentar conversão checkout"
/prd "Revenda de Ingressos"
/sales one-pager
/review ready
```

### Automático
```bash
/flow --auto           # Executa tudo sem parar
/flow research→prd     # Executa apenas research→prd
/flow --from=discovery # Retoma de discovery
```

### Status
```bash
/status                # Mostra progresso e pendências
```

## Scripts

```bash
# Criar documento a partir de template
python scripts/pf_new_doc.py --type prd --name "checkout-saas"
python scripts/pf_new_doc.py --type context --company "Q2 Ingressos"

# Gerar status
python scripts/pf_status.py

# Ver opções
python scripts/pf_new_doc.py --help
```

## Metodologias Incluídas

| Área | Metodologia | Referência |
|------|-------------|------------|
| Discovery | Teresa Torres OST | "Continuous Discovery Habits" |
| Product | Marty Cagan | "Inspired", "Empowered" |
| Requisitos | GIVEN/WHEN/THEN | BDD |
| Análise | MECE | McKinsey |
| Sizing | Top-down, Bottom-up, Value-based | Standard |

## Outputs

| Comando | Output |
|---------|--------|
| `/setup` | `.context/empresa.md` |
| `/research` | `.context/mercado-*.md` + `docs/research/` |
| `/discovery` | `docs/discovery/` |
| `/prd` | `docs/prd/` |
| `/sales` | `docs/sales/` |
| `/review` | `docs/reviews/` |
| `/status` | `.productflow/status.md` + `state.json` |

## Princípios de Design

1. **Output em arquivo** — Chat recebe apenas caminho + resumo (3-5 bullets)
2. **Templates separados** — Scripts criam arquivos, não replicam no contexto
3. **Regras centralizadas** — AGENTS.md contém regras globais (não repetir em skills)
4. **Metodologias reais** — Referências acadêmicas e de mercado
5. **Qualidade sênior** — Questionar premissas, identificar riscos, propor alternativas
6. **Estado persistente** — JSON para evitar re-perguntar informações

## Comparativo de Abordagens

### Skills vs Agentes (quando usar cada um)

| Use **Skills** quando | Use **Agentes** quando |
|----------------------|------------------------|
| Tarefa procedural e estruturada | Decisão complexa com trade-offs |
| Output bem definido | Coordenação de múltiplas skills |
| Pode ser composta com outras | Requer julgamento contextual |
| Economia de tokens é prioridade | Interação com usuário é complexa |

### Esta versão combina ambos
- **1 Agente (orchestrator)**: Coordena, decide, gerencia estado
- **6 Skills**: Executam tarefas específicas com qualidade

---

*ProductFlow v6 — Best of both worlds: economia + qualidade*
