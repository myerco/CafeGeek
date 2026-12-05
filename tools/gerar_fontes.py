"""Gera/atualiza as fichas de fontes do Clube do Livro.

Le a pasta sincronizada do Google Drive (por padrao ``fontes/`` na raiz do
repositorio) e cria ou atualiza os arquivos Markdown em
``docs/content/_clube/fontes/``. Os PDFs nunca sao copiados para o repositorio.

Campos calculados (sempre atualizados): bytes, sha256, mtime, arquivo.
Campos manuais (preservados): title, autor, ano, tipo, licenca, acesso,
drive_id, link_externo, temas, order.

Uso:
    py tools/gerar_fontes.py
    py tools/gerar_fontes.py --check
    py tools/gerar_fontes.py --fontes-dir C:/caminho/fontes

Requer PyYAML:  py -m pip install pyyaml
"""

from __future__ import annotations

import argparse
import hashlib
import io
import os
import re
import sys
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("PyYAML nao encontrado. Instale com: py -m pip install pyyaml")

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_FONTES = ROOT / "fontes"
DEFAULT_DEST = ROOT / "docs" / "content" / "_clube" / "fontes"
DRIVE_IDS_FILE = "_drive_ids.yml"
SUPPORTED = {".pdf", ".epub", ".mobi", ".txt", ".md", ".mp4", ".m4a", ".mp3"}

FRONTMATTER_RE = re.compile(r"^\ufeff?---\s*\n(.*?)\n---\s*\n?", re.S)


def slugify(value: str) -> str:
    value = unicodedata.normalize("NFKD", value)
    value = value.encode("ascii", "ignore").decode("ascii")
    value = re.sub(r"[^\w\s-]", "", value).strip().lower()
    value = re.sub(r"[-\s]+", "-", value)
    return value or "fonte"


def read_drive_ids(fontes_dir: Path) -> dict[str, str]:
    path = fontes_dir / DRIVE_IDS_FILE
    if not path.exists():
        return {}
    with io.open(path, "r", encoding="utf-8-sig") as f:
        data = yaml.safe_load(f) or {}
    return {str(k): str(v) for k, v in data.items()}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def split_frontmatter(text: str) -> tuple[dict, str]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        return {}, text
    data = yaml.safe_load(match.group(1)) or {}
    return data, text[match.end():]


def default_data(fonte_id: str, title: str, tema: str) -> dict:
    return {
        "title": title,
        "layout": "fonte",
        "excerpt": "",
        "tipo": "livro",
        "categories": ["fontes"],
        "fonte_id": fonte_id,
        "autor": "",
        "ano": "",
        "licenca": "verificar",
        "acesso": "membros",
        "drive_id": "",
        "link_externo": "",
        "temas": [tema] if tema else [],
        "order": 999,
        "sidebar": {"nav": "clube-do-livro"},
    }


def render(data: dict, body: str) -> str:
    front = yaml.safe_dump(
        data,
        allow_unicode=True,
        sort_keys=False,
        default_flow_style=False,
    )
    return f"---\n{front}---\n\n{body.lstrip()}\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Gera fichas de fontes do clube.")
    parser.add_argument("--fontes-dir", type=Path, default=DEFAULT_FONTES)
    parser.add_argument("--dest", type=Path, default=DEFAULT_DEST)
    parser.add_argument("--check", action="store_true", help="Nao grava; apenas lista.")
    args = parser.parse_args()

    if not args.fontes_dir.exists():
        print(f"Pasta de fontes nao encontrada: {args.fontes_dir}")
        print("Crie a pasta (sincronizada com o Drive) ou use --fontes-dir.")
        return 0

    args.dest.mkdir(parents=True, exist_ok=True)
    drive_ids = read_drive_ids(args.fontes_dir)
    seen: set[str] = set()
    created = updated = skipped = 0

    for path in sorted(args.fontes_dir.rglob("*")):
        if not path.is_file() or path.name.startswith("_") or path.suffix.lower() not in SUPPORTED:
            continue
        rel = path.relative_to(args.fontes_dir)
        tema = rel.parts[0] if len(rel.parts) > 1 else ""
        fonte_id = slugify(path.stem)
        if fonte_id in seen:
            print(f"AVISO: id duplicado ignorado: {fonte_id} ({rel})")
            continue
        seen.add(fonte_id)

        dest = args.dest / f"{fonte_id}.md"
        existing_data: dict = {}
        body = "## Ficha de leitura\n\nResumo, contexto e por que esta fonte foi escolhida.\n"
        if dest.exists():
            with io.open(dest, "r", encoding="utf-8-sig") as f:
                existing_data, body = split_frontmatter(f.read())

        titulo = path.stem.replace("-", " ").replace("_", " ").strip().title()
        data = default_data(fonte_id, titulo, tema)
        data.update(existing_data)
        data["fonte_id"] = fonte_id
        data["categories"] = ["fontes"]
        data["layout"] = data.get("layout") or "fonte"
        data["arquivo"] = str(rel).replace(os.sep, "/")
        data["bytes"] = path.stat().st_size
        data["sha256"] = sha256(path)
        data["mtime"] = datetime.fromtimestamp(
            path.stat().st_mtime, tz=timezone.utc
        ).isoformat(timespec="seconds")
        if not data.get("drive_id") and fonte_id in drive_ids:
            data["drive_id"] = drive_ids[fonte_id]
        temas = list(data.get("temas") or [])
        if tema and tema not in temas:
            temas.insert(0, tema)
        data["temas"] = temas

        try:
            display = dest.relative_to(ROOT)
        except ValueError:
            display = dest

        new_text = render(data, body)
        if dest.exists():
            old_text = dest.read_text(encoding="utf-8")
            if old_text == new_text:
                skipped += 1
                continue
            updated += 1
            action = "atualizado"
        else:
            created += 1
            action = "criado"

        if args.check:
            print(f"[check] {action}: {display}")
        else:
            dest.write_text(new_text, encoding="utf-8")
            print(f"{action}: {display}")

    print(f"\nResumo: {created} criado(s), {updated} atualizado(s), {skipped} sem mudanca.")
    if drive_ids:
        print(f"IDs do Drive carregados de {DRIVE_IDS_FILE}: {len(drive_ids)}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
