#!/usr/bin/env python3
"""
ProductFlow v6: Criar documento a partir de template.

Uso:
  python scripts/pf_new_doc.py --type prd --name "checkout-saas"
  python scripts/pf_new_doc.py --type context --company "Q2 Ingressos"
  python scripts/pf_new_doc.py --type research --name "mercado-revenda"
  python scripts/pf_new_doc.py --help
"""
from __future__ import annotations

import argparse
import datetime as _dt
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "docs" / "templates"

TEMPLATE_MAP = {
    "context": ("context-template.md", ".context/empresa.md"),
    "research": ("research-template.md", "docs/research/{slug}-{date}.md"),
    "discovery": ("discovery-template.md", "docs/discovery/{slug}-{date}.md"),
    "prd": ("prd-template.md", "docs/prd/{slug}.md"),
    "sales": ("sales-template.md", "docs/sales/{slug}-{date}.md"),
    "review": ("review-template.md", "docs/reviews/{slug}-review-{date}.md"),
}

def slugify(s: str) -> str:
    """Converte string para slug (lowercase, hifenizado)."""
    s = s.strip().lower()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    s = re.sub(r"-{2,}", "-", s).strip("-")
    return s or "artifact"

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Criar documento ProductFlow a partir de template"
    )
    parser.add_argument(
        "--type", "-t",
        required=True,
        choices=sorted(TEMPLATE_MAP.keys()),
        help="Tipo de documento"
    )
    parser.add_argument(
        "--name", "-n",
        default="",
        help="Nome/tema do artefato (usado no nome do arquivo)"
    )
    parser.add_argument(
        "--company", "-c",
        default="",
        help="Nome da empresa (para context)"
    )
    parser.add_argument(
        "--date", "-d",
        default=_dt.date.today().isoformat(),
        help="Data ISO (default: hoje)"
    )
    parser.add_argument(
        "--force", "-f",
        action="store_true",
        help="Sobrescrever se existir"
    )
    parser.add_argument(
        "--out", "-o",
        default="",
        help="Caminho de saída customizado"
    )
    
    args = parser.parse_args()
    
    template_file, output_pattern = TEMPLATE_MAP[args.type]
    template_path = TEMPLATES / template_file
    
    if not template_path.exists():
        raise SystemExit(f"Template não encontrado: {template_path}")
    
    # Ler template
    content = template_path.read_text(encoding="utf-8")
    
    # Substituições básicas
    content = content.replace("YYYY-MM-DD", args.date)
    if args.company:
        content = content.replace("[Nome da Empresa]", args.company)
        content = content.replace("[PLACEHOLDER]", args.company, 1)  # Primeiro placeholder = empresa
    
    # Determinar caminho de saída
    if args.out:
        target = ROOT / args.out
    else:
        slug = slugify(args.name) if args.name else "artifact"
        output_path = output_pattern.format(slug=slug, date=args.date)
        target = ROOT / output_path
    
    # Criar diretórios se necessário
    target.parent.mkdir(parents=True, exist_ok=True)
    
    # Verificar se existe
    if target.exists() and not args.force:
        raise SystemExit(f"Arquivo já existe (use --force): {target}")
    
    # Escrever arquivo
    target.write_text(content, encoding="utf-8")
    
    # Output relativo para fácil referência
    print(str(target.relative_to(ROOT)))

if __name__ == "__main__":
    main()
