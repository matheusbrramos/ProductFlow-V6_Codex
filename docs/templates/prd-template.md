# PRD: [Nome do Produto/Feature]

**Versão:** 1.0
**Data:** DD-MM-YYYY
**Status:** Rascunho | Em revisão | Aprovado
**Owner:** Matheus Ramos - matheus.ramos@q2ingressos.com.br

---

## 1. Sumário Executivo

### Problema
[1 parágrafo descrevendo o problema/dor que estamos resolvendo]

### Solução Proposta
[1 parágrafo descrevendo a solução em alto nível]

### Resultado Esperado
| Métrica | Base (atual) | Meta | Prazo |
|---------|----------|--------|-------|
| [métrica principal] | [atual] | [esperado] | [data] |

### Evidências
| Fonte | Insight | Referência |
|-------|---------|------------|
| Discovery | [insight] | docs/discovery/... |
| Research | [dado] | docs/research/... |
| Stakeholder | [input] | [nome] |

---

## 2. Contexto

### Personas / ICP
| Persona | Objetivo | Dor Principal | Contexto |
|---------|----------|---------------|----------|
| [nome] | [o que quer alcançar] | [frustração] | [situação] |

### Jornada Atual vs Desejada
| Etapa | Atual | Desejada | Gap |
|-------|-------|----------|-----|
| [etapa] | [como faz hoje] | [como deveria ser] | [problema] |

### Escopo
**Incluído (MVP):**
- [item]

**Fora de Escopo:**
- [item]

---

## 3. Requisitos Funcionais

| ID | Requisito | Prioridade | Evidência | Testável |
|----|-----------|------------|-----------|----------|
| RF-001 | O sistema deve [ação] | Must | [ref] | Sim |
| RF-002 | O sistema deve [ação] | Should | [ref] | Sim |
| RF-003 | O sistema deve [ação] | Could | [ref] | Sim |

### RF-001: [Título]

**Descrição:** [O que o sistema deve fazer]

**Critérios de Aceite:**
```gherkin
DADO [contexto/pré-condição]
QUANDO [ação do usuário]
ENTÃO [resultado esperado]
```

**Cenários de Exceção:**
| Cenário | Comportamento Esperado |
|---------|----------------------|
| [situação de erro] | [o que sistema faz] |

---

## 4. Regras de Negócio

| ID | Regra | Impacto | Exceção |
|----|-------|---------|---------|
| RN-001 | [regra de negócio] | [área afetada] | [quando não se aplica] |

### RN-001: [Título]

**Descrição:** [Detalhe da regra]

**Exemplos:**
- Se [condição], então [resultado]
- Se [condição diferente], então [resultado diferente]

---

## 5. Requisitos Não-Funcionais

### Performance
| ID | Métrica | Meta | Como Medir |
|----|---------|--------|------------|
| NFR-001 | Tempo de resposta | < 200ms (p95) | APM |
| NFR-002 | Throughput | > 1000 req/s | Load test |

### Segurança
| ID | Requisito | Criticidade | Compliance |
|----|-----------|-------------|------------|
| NFR-010 | Autenticação 2FA | Alta | - |
| NFR-011 | Dados criptografados em trânsito | Crítica | PCI-DSS |

### Disponibilidade
| ID | SLA | Janela de Manutenção |
|----|-----|---------------------|
| NFR-020 | 99.9% | Domingos 02h-06h |

---

## 6. Premissas, Restrições e Dependências

### Premissas
- [ASSUMPTION] [premissa 1]
- [ASSUMPTION] [premissa 2]

### Restrições
| Tipo | Descrição |
|------|-----------|
| Prazo | [data limite] |
| Budget | [valor ou range] |
| Legal | [requisito regulatório] |
| Técnico | [limitação de stack] |

### Dependências
| Dependência | Owner | Status | Risco |
|-------------|-------|--------|-------|
| [sistema/time] | [responsável] | [status] | Alto/Médio/Baixo |

---

## 7. Métricas de Sucesso

| Métrica | Base (atual) | Meta | Prazo | Como Medir |
|---------|----------|--------|-------|------------|
| [primária] | [atual] | [esperado] | [data] | [ferramenta] |
| [secundária] | [atual] | [esperado] | [data] | [ferramenta] |

### Critérios de reversão (rollback)
- Se [métrica] < [limiar] após [período], reverter para versão anterior
- Se [incidente crítico], rollback imediato

---

## 8. Riscos

| ID | Risco | Probabilidade | Impacto | Mitigação |
|----|-------|---------------|---------|-----------|
| R-001 | [descrição] | Alta/Média/Baixa | Alto/Médio/Baixo | [ação] |

---

## 9. [NEEDS CLARIFICATION]

| ID | Questão | Opções | Owner | Prazo |
|----|---------|--------|-------|----------|
| NC-001 | [dúvida] | [opção A / opção B] | [responsável] | [data] |

---

## Histórico de Versões

| Versão | Data | Autor | Mudanças |
|--------|------|-------|----------|
| 1.0 | DD-MM-YYYY | [nome] | Versão inicial |
