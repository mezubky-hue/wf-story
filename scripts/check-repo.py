#!/usr/bin/env python3
"""QA workflow: tautan, kelengkapan, anggaran ukuran, referensi usang, invarian utama.

Pakai: python3 scripts/check-repo.py   (exit 1 bila ada kegagalan)
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors = []


def fail(msg):
    errors.append(msg)


def slug(heading):
    s = re.sub(r"[^\w\s-]", "", heading.lower())
    return re.sub(r"\s", "-", s.strip())


def anchors(path):
    return {slug(m.group(1)) for m in re.finditer(r"^#{1,6}\s+(.+?)\s*$", path.read_text("utf-8"), re.M)}


docs = [p for p in ROOT.rglob("*.md") if ".git" not in p.parts]
active = [p for p in docs if "qa" not in p.relative_to(ROOT).parts[:1] or p.name == "README.md"]

# 1. Kelengkapan berkas
required = ["README.md", "AGENTS.md", "WORKFLOW.md", "QUALITY.md", "docs/target.md", "prompts/start.md",
            "qa/README.md", "scripts/check-repo.py", "scripts/check-story.py"]
required += [f"templates/{n}.md" for n in ("PROJECT", "CONCEPTS", "BIBLE", "OUTLINE", "CHAPTER", "LEDGER", "PUBLISH")]
for r in required:
    if not (ROOT / r).is_file():
        fail(f"berkas wajib hilang: {r}")

# 2. Tautan relatif dan anchor
link_re = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
for p in docs:
    text = re.sub(r"```.*?```", "", p.read_text("utf-8"), flags=re.S)
    for target in link_re.findall(text):
        if re.match(r"[a-z]+:", target):
            continue
        path_part, _, frag = target.partition("#")
        dest = (p.parent / path_part).resolve() if path_part else p
        rel = p.relative_to(ROOT)
        if not dest.exists():
            # tautan di template menunjuk ke lokasi relatif dalam folder proyek
            if "templates" in p.parts:
                continue
            fail(f"{rel}: tautan rusak -> {target}")
        elif frag and dest.suffix == ".md" and frag not in anchors(dest):
            fail(f"{rel}: anchor tidak ada -> {target}")

# 3. Anggaran ukuran (byte): menjaga workflow tetap ringkas
budget = {"WORKFLOW.md": 7500, "AGENTS.md": 3500, "README.md": 2200, "QUALITY.md": 2500, "docs/target.md": 3800,
          "prompts/start.md": 1200, "settings/global.md": 8200}
for name, limit in budget.items():
    f = ROOT / name
    if f.is_file() and f.stat().st_size > limit:
        fail(f"{name}: {f.stat().st_size} B > anggaran {limit} B")
for f in (ROOT / "templates").glob("*.md"):
    if f.stat().st_size > 1500:
        fail(f"templates/{f.name}: {f.stat().st_size} B > 1500 B")
total = sum(p.stat().st_size for p in active)
if total > 30000:
    fail(f"total dokumen aktif {total} B > 30000 B")

# 4. Referensi usang
stale = ["mulai-novel", "QUALITY-STANDARD", "idea-scoring", "IDEA-BANK", "DECISION-LOG", "check-repo.sh",
         "check-story.sh", "batch-01.md"]
for p in active:
    t = p.read_text("utf-8")
    for s in stale:
        if s in t:
            fail(f"{p.relative_to(ROOT)}: referensi usang '{s}'")

# 5. Invarian
wf = (ROOT / "WORKFLOW.md").read_text("utf-8") if (ROOT / "WORKFLOW.md").is_file() else ""
for i in range(8):
    if not re.search(rf"^\| {i} \|", wf, re.M):
        fail(f"WORKFLOW.md: baris tahap T{i} hilang")
for k in ("K1", "K2", "K3", "K4"):
    if k not in wf:
        fail(f"WORKFLOW.md: titik keputusan {k} hilang")
ag = (ROOT / "AGENTS.md").read_text("utf-8") if (ROOT / "AGENTS.md").is_file() else ""
for needle in ("di bawah 18", "Batas keras", "persetujuan eksplisit"):
    if needle not in ag:
        fail(f"AGENTS.md: ketentuan '{needle}' hilang")
tg = (ROOT / "docs/target.md").read_text("utf-8") if (ROOT / "docs/target.md").is_file() else ""
for r in ("SU", "13+", "17+", "21+"):
    if f"| {r} |" not in tg:
        fail(f"docs/target.md: rating {r} hilang dari matriks")

# 6. Pengaturan: skema valid, batas rating tidak menurun, tertaut di workflow
sys.path.insert(0, str(ROOT / "scripts"))
from settings import parse_profiles, parse_schema, validate_profiles, validate_schema  # noqa: E402

try:
    _schema, _errs = parse_schema()
    _prof, _perrs = parse_profiles()
    for e in _errs + _perrs + validate_schema(_schema) + validate_profiles(_schema, _prof):
        fail(e)
    if len(_schema) < 20:
        fail(f"skema pengaturan hanya {len(_schema)} kunci")
    for need in ("anak", "remaja", "remaja-akhir", "dewasa", "dewasa-penuh"):
        if need not in _prof:
            fail(f"profil wajib hilang: {need}")
    if "anak" in _prof and _prof["anak"][0] != "SU":
        fail("profil anak harus berating SU")
except FileNotFoundError:
    fail("settings/global.md hilang")
for needle in ("SETTINGS.md", "settings/global.md", "--settings", "platform"):
    if needle not in wf:
        fail(f"WORKFLOW.md: rujukan '{needle}' hilang")
for t in ("SETTINGS.md", "PLATFORM.md"):
    if not (ROOT / "templates" / t).is_file():
        fail(f"templates/{t} hilang")

if errors:
    print("GAGAL:")
    print("\n".join(f"- {e}" for e in errors))
    sys.exit(1)
print(f"OK: {len(docs)} dokumen, {total} B aktif, tanpa temuan")
