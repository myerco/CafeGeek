"""Importa temas, artigos e fontes do Clube do Livro a partir do Drive.

Le a pasta sincronizada ``fontes/`` (Google Drive), extrai os IDs dos arquivos
de uma pasta publica, canonicaliza PDFs duplicados por SHA256 e gera:

- ``docs/content/_clube/temas/*.md``
- ``docs/content/_clube/artigos/<tema>/*.md``
- ``docs/content/_clube/fontes/*.md`` (atualiza/cria)
- ``docs/content/_clube/trilhas/teoria-critica-da-sociedade.md``
- ``fontes/_drive_ids.yml`` e ``fontes/_manifest.csv``

Uso:
    py tools/importar_clube.py
    py tools/importar_clube.py --force
    py tools/importar_clube.py --root-id <id-da-pasta-publica>

Requer PyYAML:  py -m pip install pyyaml
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import sys
import unicodedata
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("PyYAML nao encontrado. Instale com: py -m pip install pyyaml")

ROOT = Path(__file__).resolve().parents[1]
FONTES = ROOT / "fontes"
CLUBE = ROOT / "docs" / "content" / "_clube"
FONTES_MD = CLUBE / "fontes"
TEMAS_MD = CLUBE / "temas"
ARTIGOS_MD = CLUBE / "artigos"
TRILHAS_MD = CLUBE / "trilhas"

DEFAULT_ROOT_ID = "1VUH8yMsj5NoLqqlaZ_1jUkLo--rg1s4a"
IGNORED_NAMES = {"_drive_ids.yml", "_manifest.csv"}
IGNORED_DIRS = {"_duplicados"}

FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n?", re.S)
RESPOSTA_RE = re.compile(r"(?im)^\s*resposta\s*:?\s*$")


def slugify(value: str) -> str:
    value = unicodedata.normalize("NFKD", value)
    value = value.encode("ascii", "ignore").decode("ascii")
    value = re.sub(r"[^\w\s-]", "", value).strip().lower()
    value = re.sub(r"[-\s]+", "-", value)
    return value or "item"


def nfc(value: str) -> str:
    return unicodedata.normalize("NFC", value)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


# ---------------------------------------------------------------------------
# Drive publico
# ---------------------------------------------------------------------------


def fetch_folder(folder_id: str) -> str:
    url = f"https://drive.google.com/drive/folders/{folder_id}?usp=sharing"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as response:
        return response.read().decode("utf-8", "replace")


def parse_drive_entries(html: str) -> list[tuple[str, str, str]]:
    match = re.search(r"window\['_DRIVE_ivd'\] = '(.*?)';", html, re.S)
    if not match:
        return []
    raw = match.group(1)
    raw = re.sub(r"\\x([0-9a-fA-F]{2})", lambda m: chr(int(m.group(1), 16)), raw)
    raw = re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m.group(1), 16)), raw)
    raw = re.sub(r'\\(?!["\\/bfnrtu])', "", raw)
    data = json.loads(raw)
    entries: list[tuple[str, str, str]] = []

    def walk(obj) -> None:
        if isinstance(obj, list):
            if (
                len(obj) >= 4
                and isinstance(obj[0], str)
                and isinstance(obj[1], list)
                and isinstance(obj[2], str)
                and isinstance(obj[3], str)
                and ("application/" in obj[3] or obj[3].startswith("text/"))
            ):
                entries.append((nfc(obj[2]), obj[0], obj[3]))
            for item in obj:
                walk(item)

    walk(data)
    return entries


def load_drive(root_id: str):
    root_entries = parse_drive_entries(fetch_folder(root_id))
    folders = [
        (name, entry_id)
        for name, entry_id, mime in root_entries
        if "folder" in mime and name != "_duplicados"
    ]
    drive_files: dict[str, str] = {}
    drive_folders: dict[str, str] = {}
    entries_by_folder: dict[str, list[tuple[str, str, str]]] = {}
    for name, folder_id in folders:
        drive_folders[name] = folder_id
        entries = parse_drive_entries(fetch_folder(folder_id))
        entries_by_folder[name] = entries
        for file_name, file_id, mime in entries:
            drive_files[f"{name}/{file_name}"] = file_id
    return drive_files, drive_folders, entries_by_folder


# ---------------------------------------------------------------------------
# Conteudo
# ---------------------------------------------------------------------------


def split_frontmatter(text: str) -> tuple[dict, str]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        return {}, text
    data = yaml.safe_load(match.group(1)) or {}
    return data, text[match.end():]


def render(data: dict, body: str) -> str:
    front = yaml.safe_dump(data, allow_unicode=True, sort_keys=False, default_flow_style=False)
    return f"---\n{front}---\n\n{body.strip()}\n"


def clean_text(text: str) -> str:
    lines = []
    for line in text.splitlines():
        if line.strip().lower() == "imagem gerada por ia":
            continue
        lines.append(line.rstrip())
    text = "\n".join(lines)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def first_paragraph(text: str) -> str:
    text = clean_text(text)
    for block in re.split(r"\n\s*\n", text):
        block = block.strip()
        if not block:
            continue
        block = re.sub(r"^#+\s*", "", block)
        block = re.sub(r"[*_`>]", "", block)
        block = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", block)
        block = re.sub(r"\s+", " ", block).strip()
        if block:
            return block[:180].rstrip() + ("..." if len(block) > 180 else "")
    return ""


def title_from_stem(stem: str) -> str:
    return re.sub(r"\s+", " ", stem.replace("_", " ")).strip()


def clean_source_title(stem: str) -> str:
    title = re.sub(r"(?i)\.pdf\b", " ", stem)
    title = re.sub(r"(?i)^texto\s*[-_ ]*base\s*[-_ ]*", "", title)
    title = re.sub(r"(?i)^texto\s*[-_ ]*", "", title)
    title = re.sub(r"(?i)^aula\s*\d+(?:[._]\d+)?\s*[-_ ]*", "", title)
    title = re.sub(r"(?i)^livro[_\s-]+", "", title)
    title = re.sub(r"(?i)^artigo[_\s-]+", "", title)
    title = re.sub(r"\s+", " ", title).strip(" -_")
    return title or stem


def theme_excerpt(text: str) -> str:
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", clean_text(text)) if p.strip()]
    for paragraph in paragraphs:
        low = paragraph.lower()
        if re.match(r"^(ol[aá]|boas-vindas|bem-vindos|seja bem)", low):
            continue
        return first_paragraph(paragraph)
    return first_paragraph(text)


def infer_tipo(name: str) -> str:
    low = name.lower()
    if "livro" in low:
        return "livro"
    if "cap" in low and "capitalismo" not in low:
        return "capitulo"
    return "artigo"


def source_body(themes: list[str], theme_titles: dict[str, str]) -> str:
    names = ", ".join(theme_titles.get(t, t) for t in themes)
    return f"## Ficha de leitura\n\nFonte do clube, vinculada ao(s) tema(s): {names}.\n"


# ---------------------------------------------------------------------------
# Inventario local
# ---------------------------------------------------------------------------


def local_inventory(fontes_dir: Path):
    files: list[Path] = []
    for path in sorted(fontes_dir.rglob("*")):
        if not path.is_file():
            continue
        if path.name in IGNORED_NAMES:
            continue
        if any(part in IGNORED_DIRS for part in path.relative_to(fontes_dir).parts):
            continue
        if path.suffix.lower() not in {".pdf", ".md"}:
            continue
        files.append(path)
    return files


def relpath(path: Path, base: Path) -> str:
    return "/".join(nfc(part) for part in path.relative_to(base).parts)


# ---------------------------------------------------------------------------
# Principal
# ---------------------------------------------------------------------------


def main() -> int:
    parser = argparse.ArgumentParser(description="Importa o clube do Drive.")
    parser.add_argument("--root-id", default=DEFAULT_ROOT_ID)
    parser.add_argument("--fontes-dir", type=Path, default=FONTES)
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    if not args.fontes_dir.exists():
        print(f"Pasta nao encontrada: {args.fontes_dir}")
        return 1

    drive_files: dict[str, str] = {}
    drive_folders: dict[str, str] = {}
    entries_by_folder: dict[str, list[tuple[str, str, str]]] = {}
    try:
        drive_files, drive_folders, entries_by_folder = load_drive(args.root_id)
        print(f"Drive: {len(drive_folders)} pastas, {len(drive_files)} arquivos mapeados.")
    except Exception as exc:
        print(f"AVISO: nao foi possivel ler o Drive publico ({exc}).")
        print("Seguindo sem IDs novos; preencha fontes/_drive_ids.yml manualmente.")

    files = local_inventory(args.fontes_dir)
    pdfs = [p for p in files if p.suffix.lower() == ".pdf"]
    mds = [p for p in files if p.suffix.lower() == ".md"]
    print(f"Local: {len(pdfs)} PDFs, {len(mds)} Markdown.")

    for path in pdfs:
        rel = relpath(path, args.fontes_dir)
        if drive_files and rel not in drive_files:
            print(f"AVISO: PDF sem correspondencia no Drive: {rel}")

    # Fontes existentes
    existing_by_id: dict[str, dict] = {}
    existing_by_hash: dict[str, dict] = {}
    for path in sorted(FONTES_MD.glob("*.md")):
        text = path.read_text(encoding="utf-8-sig")
        data, body = split_frontmatter(text)
        if not data.get("fonte_id"):
            continue
        record = {"path": path, "data": data, "body": body}
        existing_by_id[str(data["fonte_id"])] = record
        if data.get("sha256"):
            existing_by_hash[str(data["sha256"])] = record

    # Agrupa PDFs por hash
    hash_cache: dict[str, str] = {}
    groups: dict[str, list[tuple[str, str, Path]]] = {}
    for path in pdfs:
        rel = relpath(path, args.fontes_dir)
        digest = sha256(path)
        hash_cache[rel] = digest
        theme = rel.split("/", 1)[0]
        groups.setdefault(digest, []).append((rel, theme, path))

    canonical: dict[str, dict] = {}
    used_ids: set[str] = set(existing_by_id)
    order = 1
    for digest, occurrences in sorted(groups.items(), key=lambda item: item[0]):
        occurrences.sort(key=lambda item: (("-1" in item[0]), len(item[0]), item[0]))
        existing = existing_by_hash.get(digest)
        if existing:
            data = dict(existing["data"])
            fonte_id = str(data["fonte_id"])
            body = existing["body"]
        else:
            rel, theme, path = occurrences[0]
            base_id = slugify(path.stem)
            fonte_id = base_id
            suffix = 2
            while fonte_id in used_ids:
                fonte_id = f"{base_id}-{suffix}"
                suffix += 1
            data = {
                "title": clean_source_title(path.stem),
                "layout": "fonte",
                "excerpt": "",
                "tipo": infer_tipo(path.name),
                "categories": ["fontes"],
                "fonte_id": fonte_id,
                "autor": "",
                "ano": "",
                "licenca": "verificar",
                "acesso": "membros",
                "drive_id": "",
                "link_externo": "",
                "temas": [],
                "order": order,
                "sidebar": {"nav": "clube-do-livro"},
            }
            body = ""
        used_ids.add(fonte_id)
        order += 1

        themes = set(data.get("temas") or [])
        for rel, theme, path in occurrences:
            themes.add(slugify(theme))
        data["temas"] = sorted(themes)
        data["arquivo"] = data.get("arquivo") or relpath(occurrences[0][2], args.fontes_dir)
        data["bytes"] = occurrences[0][2].stat().st_size
        data["sha256"] = digest
        if not data.get("drive_id"):
            data["drive_id"] = drive_files.get(data["arquivo"], "")
        if not body:
            body = ""
        canonical[digest] = {"data": data, "body": body, "occurrences": occurrences}

    # Mapa tema -> fonte_ids
    theme_sources: dict[str, list[str]] = {}
    theme_files: dict[str, list[Path]] = {}
    theme_titles: dict[str, str] = {}
    for path in pdfs + mds:
        rel = relpath(path, args.fontes_dir)
        theme_folder = rel.split("/", 1)[0]
        theme_id = slugify(theme_folder)
        theme_titles[theme_id] = theme_folder
        theme_files.setdefault(theme_folder, []).append(path)
        if path.suffix.lower() == ".pdf":
            digest = hash_cache[rel]
            fonte_id = str(canonical[digest]["data"]["fonte_id"])
            theme_sources.setdefault(theme_id, [])
            if fonte_id not in theme_sources[theme_id]:
                theme_sources[theme_id].append(fonte_id)

    # Grava fichas de fontes
    for digest, item in canonical.items():
        data = item["data"]
        dest = FONTES_MD / f"{data['fonte_id']}.md"
        if dest.exists():
            old_data, old_body = split_frontmatter(dest.read_text(encoding="utf-8-sig"))
            merged = dict(data)
            for key in [
                "title",
                "autor",
                "ano",
                "tipo",
                "licenca",
                "acesso",
                "drive_id",
                "link_externo",
                "excerpt",
                "order",
                "sidebar",
            ]:
                if key in old_data:
                    merged[key] = old_data[key]
            merged["layout"] = "fonte"
            merged["categories"] = ["fontes"]
            merged["temas"] = data["temas"]
            merged["arquivo"] = data["arquivo"]
            merged["bytes"] = data["bytes"]
            merged["sha256"] = data["sha256"]
            data = merged
            body = old_body or item["body"]
        else:
            body = source_body(data["temas"], theme_titles)
        dest.write_text(render(data, body), encoding="utf-8")

    # _drive_ids.yml
    drive_ids = {str(item["data"]["fonte_id"]): str(item["data"].get("drive_id") or "") for item in canonical.values()}
    lines = [
        "# Preencha o ID do arquivo no Google Drive para cada fonte.",
        "# Gerado por tools/importar_clube.py.",
        "",
    ]
    for fonte_id in sorted(drive_ids):
        lines.append(f'{fonte_id}: "{drive_ids[fonte_id]}"')
    (args.fontes_dir / "_drive_ids.yml").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # _manifest.csv
    with io.open(args.fontes_dir / "_manifest.csv", "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["tema", "arquivo", "fonte_id", "drive_id", "sha256", "bytes", "duplicado_de"])
        for path in pdfs:
            rel = relpath(path, args.fontes_dir)
            digest = hash_cache[rel]
            data = canonical[digest]["data"]
            is_dup = data["arquivo"] != rel
            writer.writerow([
                rel.split("/", 1)[0],
                rel,
                data["fonte_id"],
                data.get("drive_id", ""),
                digest,
                path.stat().st_size,
                data["arquivo"] if is_dup else "",
            ])

    # Temas
    non_empty = [
        folder
        for folder in theme_files
        if folder != "teoria-critica" and any(p.suffix.lower() == ".pdf" for p in theme_files[folder])
    ]
    non_empty.sort()
    for index, folder in enumerate(non_empty, start=2):
        theme_id = slugify(folder)
        intro = args.fontes_dir / folder / f"{folder}.md"
        intro_text = clean_text(intro.read_text(encoding="utf-8-sig")) if intro.exists() else ""
        dest = TEMAS_MD / f"{theme_id}.md"
        if dest.exists() and not args.force:
            print(f"mantido: tema {theme_id}")
        else:
            data = {
                "title": folder,
                "layout": "tema",
                "tipo": "temas",
                "categories": ["temas"],
                "tema_id": theme_id,
                "excerpt": theme_excerpt(intro_text),
                "fontes": theme_sources.get(theme_id, []),
                "status": "ativo",
                "order": index,
                "drive_folder": f"https://drive.google.com/drive/folders/{drive_folders.get(folder, '')}" if drive_folders.get(folder) else "",
                "sidebar": {"nav": "clube-do-livro"},
            }
            dest.write_text(render(data, intro_text), encoding="utf-8")
            print(f"criado: tema {theme_id}")

    # Atualiza o tema piloto
    pilot = TEMAS_MD / "teoria-critica.md"
    if pilot.exists():
        data, body = split_frontmatter(pilot.read_text(encoding="utf-8-sig"))
        if drive_folders.get("teoria-critica") and not data.get("drive_folder"):
            data["drive_folder"] = f"https://drive.google.com/drive/folders/{drive_folders['teoria-critica']}"
            pilot.write_text(render(data, body), encoding="utf-8")
            print("atualizado: tema teoria-critica (drive_folder)")

    # Artigos
    for folder in non_empty:
        theme_id = slugify(folder)
        intro_name = f"{folder}.md"
        lesson_paths = [p for p in theme_files[folder] if p.suffix.lower() == ".md" and p.name != intro_name]
        drive_order = {name: i for i, (name, _, _) in enumerate(entries_by_folder.get(folder, []))}
        lesson_paths.sort(key=lambda p: (drive_order.get(p.name, 999), p.name))
        for index, path in enumerate(lesson_paths, start=1):
            slug = slugify(path.stem)
            dest_dir = ARTIGOS_MD / theme_id
            dest = dest_dir / f"{slug}.md"
            if dest.exists() and not args.force:
                print(f"mantido: artigo {theme_id}/{slug}")
                continue
            dest_dir.mkdir(parents=True, exist_ok=True)
            text = clean_text(path.read_text(encoding="utf-8-sig"))
            parts = RESPOSTA_RE.split(text, maxsplit=1)
            before = clean_text(parts[0])
            answer = clean_text(parts[1]) if len(parts) > 1 else ""
            body = before
            if answer:
                body += (
                    "\n\n<details class=\"clube-spoiler\">\n"
                    "  <summary>Proposta de resposta</summary>\n"
                    "  <div class=\"clube-spoiler__content\" markdown=\"1\">\n\n"
                    f"{answer}\n\n"
                    "  </div>\n"
                    "</details>\n"
                )
            data = {
                "title": title_from_stem(path.stem),
                "layout": "artigo",
                "categories": ["artigos"],
                "artigo_id": f"{theme_id}-{slug}",
                "excerpt": first_paragraph(before),
                "date": datetime.fromtimestamp(
                    path.stat().st_mtime, tz=timezone(timedelta(hours=-4))
                ).isoformat(timespec="seconds"),
                "tema": theme_id,
                "tags": ["Clube do Livro", folder] + (["Atividade"] if "sondagem" in slug else []),
                "order": index,
                "permalink": f"/clube/artigos/{theme_id}/{slug}/",
                "sidebar": {"nav": "clube-do-livro"},
            }
            dest.write_text(render(data, body), encoding="utf-8")
            print(f"criado: artigo {theme_id}/{slug}")

    # Trilha
    trilha = TRILHAS_MD / "teoria-critica-da-sociedade.md"
    if not trilha.exists() or args.force:
        temas = ["teoria-critica"] + [slugify(folder) for folder in non_empty]
        data = {
            "title": "Teoria Crítica da Sociedade",
            "layout": "trilha",
            "categories": ["trilhas"],
            "trilha_id": "teoria-critica-da-sociedade",
            "excerpt": "Sequência de temas para estudar a teoria crítica da sociedade, da introdução aos fundamentos e às lutas contemporâneas.",
            "temas": temas,
            "order": 1,
            "sidebar": {"nav": "clube-do-livro"},
        }
        body = (
            "Esta trilha organiza os temas do clube em uma sequência de leitura: "
            "começa pela introdução, passa pelos fundamentos da teoria crítica e "
            "pelas disputas sobre capitalismo, gênero, raça, democracia, cultura e Estado."
        )
        trilha.write_text(render(data, body), encoding="utf-8")
        print("criado: trilha teoria-critica-da-sociedade")
    else:
        print("mantido: trilha teoria-critica-da-sociedade")

    print("\nResumo:")
    print(f"- fontes canonicas: {len(canonical)}")
    print(f"- temas novos: {len(non_empty)}")
    print(f"- artigos: {sum(len([p for p in theme_files[f] if p.suffix.lower() == '.md' and p.name != f'{f}.md']) for f in non_empty)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
