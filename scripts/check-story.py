#!/usr/bin/env python3
"""QA naskah: kelengkapan per tahap, rating, placeholder, kecocokan bab dengan outline.

Pakai: python3 scripts/check-story.py stories/<folder> [--release] [--settings]
--release (atau Tahap >= T6) menjadikan placeholder sebagai kegagalan.
--settings mencetak pengaturan efektif (skema global + SETTINGS.md, dipangkas rating).
Exit 1 bila ada kegagalan.
"""
import re
import sys
from pathlib import Path

if len(sys.argv) < 2:
    sys.exit("pakai: check-story.py stories/<folder> [--release]")
d = Path(sys.argv[1])
release = "--release" in sys.argv
errors, warns = [], []


def read(name):
    f = d / name
    return f.read_text("utf-8") if f.is_file() else None


proj = read("PROJECT.md")
if proj is None:
    sys.exit(f"GAGAL: {d}/PROJECT.md tidak ada")

m = re.search(r"\*\*Tahap:\*\*\s*T(\d)", proj)
stage = int(m.group(1)) if m else 0
if not m:
    warns.append("PROJECT.md: Tahap tidak terbaca, dianggap T0")
release = release or stage >= 6

# Premis dan target
sec_p = re.search(r"## Premis asli[^\n]*\n(.*?)(?=\n## |\Z)", proj, re.S)
quote = "".join(l[1:].strip() for l in (sec_p.group(1) if sec_p else "").splitlines() if l.startswith(">"))
if not quote:
    errors.append("PROJECT.md: premis asli kosong")
rm = re.search(r"\*\*Rating:\*\*\s*(.+)", proj)
rating = ""
if rm:
    cand = re.findall(r"(?<![\w+])(SU|13\+|17\+|21\+)(?![\w+])", rm.group(1))
    rating = cand[0] if len(set(cand)) == 1 else ""
if stage >= 1 and not rating:
    errors.append("PROJECT.md: rating belum dipilih tunggal (SU/13+/17+/21+)")

# Pengaturan: SETTINGS.md (opsional) divalidasi terhadap skema global dan batas rating
from settings import evaluate, parse_overrides, parse_profiles, parse_schema, validate_profiles, validate_schema

schema, serrs = parse_schema()
profiles, perrs = parse_profiles()
serrs += validate_schema(schema) + perrs + validate_profiles(schema, profiles)
errors += serrs
eff = {}
if not serrs:
    sett = read("SETTINGS.md")
    overrides, oerrs = parse_overrides(sett) if sett is not None else ([], [])
    eff, eerrs = evaluate(schema, profiles, overrides, rating)
    errors += oerrs + eerrs

# Kelengkapan per tahap
need = {1: "CONCEPTS.md", 2: "BIBLE.md", 3: "OUTLINE.md", 4: "LEDGER.md", 7: "PUBLISH.md"}
for s, name in need.items():
    if stage >= s and read(name) is None:
        (warns if name == "CONCEPTS.md" else errors).append(f"tahap T{stage} tetapi {name} tidak ada")

# Bab vs outline
chapters = sorted((d / "chapters").glob("*.md")) if (d / "chapters").is_dir() else []
outline = read("OUTLINE.md") or ""
planned = set(re.findall(r"^\|\s*(\d{2,3})\s*\|", outline, re.M))
have = {re.match(r"(\d+)", c.name).group(1).zfill(2) for c in chapters if re.match(r"\d+", c.name)}
planned = {p.zfill(2) for p in planned}
if stage >= 4 and planned:
    miss = sorted(planned - have)
    extra = sorted(have - planned)
    if miss:
        (errors if stage >= 5 else warns).append(f"bab di outline belum ada: {', '.join(miss)}")
    if extra:
        warns.append(f"bab tidak ada di outline: {', '.join(extra)}")

# Placeholder
pat = re.compile(r"\bTBD\b|\bTODO\b|\bFIXME\b|\bXXX\b|\[\[|\[Teks bab\]|<!--|\[judul\]|\[\.\.\.\]")
for c in chapters:
    for i, line in enumerate(c.read_text("utf-8").splitlines(), 1):
        if pat.search(line):
            (errors if release else warns).append(f"{c.name}:{i} placeholder: {line.strip()[:60]}")

# Gerbang konten dewasa
if rating in ("17+", "21+"):
    bible = read("BIBLE.md") or ""
    sec = re.search(r"## Tokoh\n(.*?)(?:\n## |\Z)", bible, re.S)
    if sec:
        rows = [r for r in sec.group(1).splitlines() if r.startswith("|") and not re.match(r"\|[\s\-|]+\|?$", r)][1:]
        for r in rows:
            cells = [x.strip() for x in r.strip("|").split("|")]
            if len(cells) > 1 and cells[0] and not cells[1]:
                (errors if rating == "21+" else warns).append(f"BIBLE.md: usia/status dewasa kosong untuk '{cells[0]}'")
    elif stage >= 2:
        warns.append("BIBLE.md: bagian Tokoh tidak ditemukan")

for w in warns:
    print(f"PERINGATAN: {w}")
if errors:
    print("GAGAL:")
    print("\n".join(f"- {e}" for e in errors))
    sys.exit(1)
print(f"OK: {d.name} T{stage}, rating {rating or '-'}, {len(chapters)} bab, {len(warns)} peringatan")
if "--settings" in sys.argv:
    print("Pengaturan efektif:")
    for k, (v, note) in eff.items():
        print(f"{k}={v}" + (f"  # {note}" if note else ""))
