#!/usr/bin/env python3
"""
ProductFlow v6: Gerar status do projeto e state.json.

Uso:
  python scripts/pf_status.py
  python scripts/pf_status.py --json  # Output apenas JSON
  python scripts/pf_status.py --md    # Output apenas Markdown

Outputs:
  - .productflow/state.json
  - .productflow/status.md
"""
from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

ROOT = Path(__file__).resolve().parents[1]
STATE_PATH = ROOT / ".productflow" / "state.json"
STATUS_PATH = ROOT / ".productflow" / "status.md"

# Padrões de tags para contar
TAG_PATTERNS = {
    "ASSUMPTION": re.compile(r"\[ASSUMPTION\]", re.IGNORECASE),
    "NEEDS_CLARIFICATION": re.compile(r"\[NEEDS\s+CLARIFICATION\]", re.IGNORECASE),
    "PLACEHOLDER": re.compile(r"\[PLACEHOLDER\]", re.IGNORECASE),
}

# Ordem do pipeline
PIPELINE = ["setup", "research", "discovery", "prd", "sales", "review"]

@dataclass
class ProjectState:
    """Estado do projeto ProductFlow."""
    project: str
    last_updated: str
    completed: list[str]
    current: Optional[str]
    pending: list[str]
    artifacts: dict[str, Optional[str]]
    tags: dict[str, int]
    scanned_files: list[str]

def get_newest_file(pattern: str) -> Optional[Path]:
    """Retorna o arquivo mais recente que match o pattern."""
    files = list(ROOT.glob(pattern))
    files = [p for p in files if p.is_file()]
    if not files:
        return None
    return max(files, key=lambda p: p.stat().st_mtime)

def count_tags(path: Path) -> dict[str, int]:
    """Conta tags em um arquivo."""
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except Exception:
        return {k: 0 for k in TAG_PATTERNS}
    return {k: len(p.findall(text)) for k, p in TAG_PATTERNS.items()}

def get_project_name() -> str:
    """Extrai nome do projeto do contexto."""
    context = ROOT / ".context" / "empresa.md"
    if context.exists():
        try:
            text = context.read_text(encoding="utf-8")
            # Procura por "Projeto em Foco" ou "Nome"
            for line in text.split("\n"):
                if "Nome" in line and "|" in line:
                    parts = line.split("|")
                    if len(parts) >= 2:
                        name = parts[1].strip()
                        if name and name != "[PLACEHOLDER]":
                            return name
        except Exception:
            pass
    return ROOT.name

def determine_stage(artifacts: dict[str, Optional[str]]) -> tuple[list[str], Optional[str], list[str]]:
    """Determina etapas completas, atual e pendentes."""
    completed = []
    current = None
    pending = []
    
    stage_checks = {
        "setup": artifacts.get("context"),
        "research": artifacts.get("research_latest"),
        "discovery": artifacts.get("discovery_latest"),
        "prd": artifacts.get("prd_latest"),
        "sales": artifacts.get("sales_latest"),
        "review": artifacts.get("review_latest"),
    }
    
    found_incomplete = False
    for stage in PIPELINE:
        if stage_checks.get(stage):
            if not found_incomplete:
                completed.append(stage)
            else:
                pending.append(stage)  # Artefato existe mas está fora de ordem
        else:
            if not found_incomplete:
                current = stage
                found_incomplete = True
            else:
                pending.append(stage)
    
    return completed, current, pending

def collect_state() -> ProjectState:
    """Coleta estado atual do projeto."""
    # Mapear artefatos
    context = ROOT / ".context" / "empresa.md"
    artifacts = {
        "context": str(context.relative_to(ROOT)) if context.exists() else None,
        "mercado": None,
        "research_latest": None,
        "discovery_latest": None,
        "prd_latest": None,
        "sales_latest": None,
        "review_latest": None,
    }
    
    # Encontrar mercado
    mercado_files = list((ROOT / ".context").glob("mercado-*.md"))
    if mercado_files:
        latest = max(mercado_files, key=lambda p: p.stat().st_mtime)
        artifacts["mercado"] = str(latest.relative_to(ROOT))
    
    # Encontrar últimos de cada tipo
    for key, pattern in [
        ("research_latest", "docs/research/*.md"),
        ("discovery_latest", "docs/discovery/*.md"),
        ("prd_latest", "docs/prd/*.md"),
        ("sales_latest", "docs/sales/*.md"),
        ("review_latest", "docs/reviews/*.md"),
    ]:
        newest = get_newest_file(pattern)
        if newest:
            artifacts[key] = str(newest.relative_to(ROOT))
    
    # Contar tags em todos os artefatos
    total_tags = {"ASSUMPTION": 0, "NEEDS_CLARIFICATION": 0, "PLACEHOLDER": 0}
    scanned = []
    
    for key, rel_path in artifacts.items():
        if rel_path:
            path = ROOT / rel_path
            if path.exists():
                scanned.append(rel_path)
                tags = count_tags(path)
                for tag, count in tags.items():
                    total_tags[tag] += count
    
    # Determinar estágio
    completed, current, pending = determine_stage(artifacts)
    
    return ProjectState(
        project=get_project_name(),
        last_updated=datetime.now(timezone.utc).isoformat(timespec="seconds"),
        completed=completed,
        current=current,
        pending=pending,
        artifacts=artifacts,
        tags=total_tags,
        scanned_files=scanned,
    )

def generate_status_md(state: ProjectState) -> str:
    """Gera arquivo status.md."""
    def fmt(path: Optional[str]) -> str:
        return f"`{path}`" if path else "_(não existe)_"
    
    def check(path: Optional[str]) -> str:
        return "[x]" if path else "[ ]"
    
    # Próximo passo sugerido
    next_step = f"/{'setup' if not state.current else state.current}"
    
    return f"""# ProductFlow Status

**Projeto:** {state.project}
**Atualizado:** {state.last_updated}

## Pipeline

| Etapa | Status | Artefato |
|-------|--------|----------|
| setup | {check(state.artifacts.get('context'))} | {fmt(state.artifacts.get('context'))} |
| research | {check(state.artifacts.get('research_latest'))} | {fmt(state.artifacts.get('research_latest'))} |
| discovery | {check(state.artifacts.get('discovery_latest'))} | {fmt(state.artifacts.get('discovery_latest'))} |
| prd | {check(state.artifacts.get('prd_latest'))} | {fmt(state.artifacts.get('prd_latest'))} |
| sales | {check(state.artifacts.get('sales_latest'))} | {fmt(state.artifacts.get('sales_latest'))} |
| review | {check(state.artifacts.get('review_latest'))} | {fmt(state.artifacts.get('review_latest'))} |

## Progresso

- **Completos:** {', '.join(state.completed) if state.completed else 'nenhum'}
- **Atual:** {state.current or 'todos completos'}
- **Pendentes:** {', '.join(state.pending) if state.pending else 'nenhum'}

## Tags Pendentes

| Tag | Quantidade |
|-----|------------|
| [ASSUMPTION] | {state.tags['ASSUMPTION']} |
| [NEEDS CLARIFICATION] | {state.tags['NEEDS_CLARIFICATION']} |
| [PLACEHOLDER] | {state.tags['PLACEHOLDER']} |

## Próximo Passo

→ `{next_step}`

---
_Arquivos escaneados: {len(state.scanned_files)}_
"""

def main() -> None:
    parser = argparse.ArgumentParser(description="Gerar status do projeto ProductFlow")
    parser.add_argument("--json", action="store_true", help="Output apenas JSON")
    parser.add_argument("--md", action="store_true", help="Output apenas Markdown")
    args = parser.parse_args()
    
    # Garantir diretório existe
    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    
    # Coletar estado
    state = collect_state()
    
    # Escrever JSON
    if not args.md:
        STATE_PATH.write_text(
            json.dumps(asdict(state), indent=2, ensure_ascii=False),
            encoding="utf-8"
        )
        if args.json:
            print(STATE_PATH.relative_to(ROOT))
            return
    
    # Escrever Markdown
    if not args.json:
        status_md = generate_status_md(state)
        STATUS_PATH.write_text(status_md, encoding="utf-8")
        print(STATUS_PATH.relative_to(ROOT))

if __name__ == "__main__":
    main()
