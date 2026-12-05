"""Valida a consistencia das fichas de fontes e temas do Clube do Livro.

Checa frontmatter, IDs duplicados, referencias entre temas e fontes, licenca,
acesso, links e, quando a pasta local existe, o hash dos arquivos.

Uso:
    py tools/validar_fontes.py
    py tools/validar_fontes.py --fontes-dir C:/caminho/fontes

Requer PyYAML:  py -m pip install pyyaml
"""

from __future__ import annotations

import argparse
import hashlib
import io
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("PyYAML nao encontrado. Instale com: py -m pip install pyyaml")

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CLUBE = ROOT / "docs" / "content" / "_clube"
DEFAULT_FONTES = ROOT / "fontes"

FRONTMATTER_RE = re.compile(r"^\ufeff?---\s*\n(.*?)\n---\s*\n?", re.S)
VALID_ACESSO = {"publico", "membros"}


def load_frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8-sig")
    match = FRONTMATTER_RE.match(text)
    if not match:
        raise ValueError("sem frontmatter")
    return yaml.safe_load(match.group(1)) or {}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description="Valida fichas do clube.")
    parser.add_argument("--fontes-dir", type=Path, default=DEFAULT_FONTES)
    parser.add_argument("--clube", type=Path, default=DEFAULT_CLUBE)
    args = parser.parse_args()

    fontes_md = args.clube / "fontes"
    temas_md = args.clube / "temas"
    errors: list[str] = []
    warnings: list[str] = []

    temas: dict[str, dict] = {}
    for path in sorted(temas_md.glob("*.md")):
        if path.name.startswith("."):
            continue
        try:
            data = load_frontmatter(path)
        except Exception as exc:
            errors.append(f"{path.name}: {exc}")
            continue
        tema_id = str(data.get("tema_id") or "")
        if not tema_id:
            errors.append(f"{path.name}: falta tema_id")
            continue
        if tema_id in temas:
            errors.append(f"tema_id duplicado: {tema_id}")
        data["_path"] = path
        temas[tema_id] = data

    fontes: dict[str, dict] = {}
    for path in sorted(fontes_md.glob("*.md")):
        if path.name.startswith("."):
            continue
        try:
            data = load_frontmatter(path)
        except Exception as exc:
            errors.append(f"{path.name}: {exc}")
            continue
        fonte_id = str(data.get("fonte_id") or "")
        if not fonte_id:
            errors.append(f"{path.name}: falta fonte_id")
            continue
        if fonte_id in fontes:
            errors.append(f"fonte_id duplicado: {fonte_id}")
        if "fontes" not in (data.get("categories") or []):
            errors.append(f"{path.name}: categories deve conter 'fontes'")
        if not data.get("licenca"):
            errors.append(f"{path.name}: falta licenca")
        acesso = str(data.get("acesso") or "")
        if acesso and acesso not in VALID_ACESSO:
            errors.append(f"{path.name}: acesso invalido '{acesso}'")
        if acesso == "publico" and str(data.get("licenca")).lower() == "restrito":
            errors.append(f"{path.name}: acesso publico com licenca restrito")
        if not data.get("drive_id") and not data.get("link_externo"):
            warnings.append(f"{path.name}: sem drive_id nem link_externo")
        for tema_id in data.get("temas") or []:
            if tema_id not in temas:
                errors.append(f"{path.name}: tema inexistente '{tema_id}'")
        data["_path"] = path
        fontes[fonte_id] = data

    for tema_id, data in temas.items():
        for fonte_id in data.get("fontes") or []:
            if fonte_id not in fontes:
                errors.append(f"tema {tema_id}: fonte inexistente '{fonte_id}'")
            elif tema_id not in (fontes[fonte_id].get("temas") or []):
                warnings.append(
                    f"fonte {fonte_id} nao lista o tema {tema_id} em 'temas'"
                )

    if args.fontes_dir.exists():
        for fonte_id, data in fontes.items():
            arquivo = data.get("arquivo")
            if not arquivo:
                continue
            local = args.fontes_dir / arquivo
            if not local.exists():
                errors.append(f"{fonte_id}: arquivo ausente em {local}")
                continue
            esperado = data.get("sha256")
            if esperado and sha256(local) != esperado:
                errors.append(f"{fonte_id}: sha256 divergente ({arquivo})")

    for warning in warnings:
        print(f"AVISO: {warning}")
    if errors:
        print("\nERROS:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(
        f"OK: {len(temas)} tema(s), {len(fontes)} fonte(s), "
        f"{len(warnings)} aviso(s)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
