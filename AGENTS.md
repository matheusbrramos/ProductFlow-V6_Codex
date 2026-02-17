# Q2 Ingressos - Regras de Projeto (Codex)

Este arquivo define regras locais do projeto e herda o padrao global de `AGENTS.md` na raiz do workspace.

## Contexto obrigatorio (ordem)

1. `_shared/.context/empresa-q2.md` (contexto global da empresa)
2. `.context/projeto.md` (quando existir)
3. Artefatos relevantes em `docs/`
4. `Organização da equipe/files/modelo-operacional-produto.md` para checagens de maturidade/operacao

## Padrões de entregáveis

- Idioma: PT-BR (norma culta) para Discovery, Research, PRD, Stories e Sales.
- Data no conteudo: `DD-MM-YYYY`.
- Nome de arquivo: `YYYY-MM-DD`.
- Autor padrao: `Matheus Ramos - matheus.ramos@q2ingressos.com.br`.

## Compliance PT-BR

- Validar conteudo textual (`md`, `html`, `txt`) apos geracao.
- Script: `_shared/scripts/validate_ptbr_content.py`.
- Politica: `_shared/config/ptbr-language-policy.yaml`.
- Relatorio: `_shared/coach/idioma-compliance-YYYY-MM-DD.md`.
- Regra de bloqueio: somente `P0 + alta` em `gate-mode=mandatory`.

## Saidas padrao

- Contexto do projeto: `.context/`
- Entregaveis: `docs/{discovery,research,prd,stories,sales,reviews}/`
- Briefings: `docs/briefings/`
- Templates: `docs/templates/`

## Regras de trabalho

1. Nao sobrescrever artefatos existentes sem confirmacao explicita.
2. Nao inventar dado: marcar lacunas com `[ASSUMPTION]` ou `[NEEDS CLARIFICATION]`.
3. Separar output de outcome e exigir evidencia minima para decisoes de produto.
4. Usar os templates existentes antes de criar estrutura nova.

## Product Coaching (quando aplicavel)

- `$q2-product-coach-orchestrator objective="<texto>" project="<pasta>" level="<0|1|2|3>"`
- `$q2-product-coach-supervisor mode=<conversation|artifact|weekly> project="<pasta>"`
- `$q2-product-coach-diagnostic project="<pasta>" level="<0|1|2|3>"`
- `$q2-product-coach-gpm-rituals week="<YYYY-WW>" project="<pasta|optional>"`
- `$q2-product-coach-refresh month="<YYYY-MM>"`

## Contratos de log

- `<project>/.coach/observations-YYYY-MM-DD.md`
- `<project>/.coach/weekly-scorecard-YYYY-WW.md`
- `_shared/coach/weekly-executive-summary-YYYY-WW.md`
- `_shared/coach/monthly-theory-refresh-YYYY-MM.md`
