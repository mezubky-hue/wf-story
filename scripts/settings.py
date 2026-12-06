"""Pustaka pengaturan: skema, profil, batas platform, validasi override, nilai efektif."""
import re
from pathlib import Path

RATINGS = ["SU", "13+", "17+", "21+"]
ROOT = Path(__file__).resolve().parent.parent
GLOBAL = ROOT / "settings" / "global.md"
PLATFORMS = ROOT / "platforms"
SPECIAL = ("profil", "platform")


def _cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def _rows(section_text, header):
    for line in section_text.splitlines():
        if line.startswith("|") and not re.fullmatch(r"\|[\s:\-|]+\|?", line.strip()):
            c = _cells(line)
            if c[0] != header:
                yield c


def _section(text, name):
    m = re.search(rf"^## {name}\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def parse_schema(path=GLOBAL):
    """Return (schema, errors). schema[key] = dict(default, options|None, lo, hi, caps|None)."""
    schema, errs = {}, []
    for c in _rows(_section(Path(path).read_text("utf-8"), "Skema"), "Kunci"):
        if len(c) != 5 or not all(c):
            errs.append(f"skema: baris tidak lengkap: {c[0]}")
            continue
        key, default, opts, caps, _ = c
        if key in schema:
            errs.append(f"skema: kunci ganda: {key}")
        e = {"default": default, "options": None, "lo": 0, "hi": 0, "caps": None}
        rng = re.fullmatch(r"angka (\d+)-(\d+)", opts)
        if rng:
            e["lo"], e["hi"] = int(rng[1]), int(rng[2])
        else:
            e["options"] = [o.strip() for o in opts.split(",")]
        if caps != "-":
            e["caps"] = [x.strip() for x in caps.split("/")]
        schema[key] = e
    if not schema:
        errs.append("skema: kosong")
    return schema, errs


def valid_value(e, v):
    if e["options"] is None:
        return v.isdigit() and e["lo"] <= int(v) <= e["hi"]
    return v in e["options"]


def _idx(e, v):
    return e["options"].index(v)


def validate_schema(schema):
    errs = []
    for k, e in schema.items():
        if k in SPECIAL:
            errs.append(f"skema {k}: nama dicadangkan")
        if not valid_value(e, e["default"]):
            errs.append(f"skema {k}: default '{e['default']}' tidak valid")
        if e["caps"] is None:
            continue
        if e["options"] is None or len(e["caps"]) != 4 or any(x not in e["options"] for x in e["caps"]):
            errs.append(f"skema {k}: kolom Maks harus 4 nilai dari Pilihan")
            continue
        idx = [_idx(e, x) for x in e["caps"]]
        if idx != sorted(idx):
            errs.append(f"skema {k}: Maks harus tidak menurun dari SU ke 21+")
    return errs


def parse_profiles(path=GLOBAL):
    """Return (profiles, errors). profiles[name] = (rating, {key: value})."""
    profiles, errs = {}, []
    for c in _rows(_section(Path(path).read_text("utf-8"), "Profil"), "Profil"):
        if len(c) != 4 or not all(c):
            errs.append(f"profil: baris tidak lengkap: {c[0]}")
            continue
        name, rating, ov, _ = c
        pairs = {}
        for part in ([] if ov == "-" else ov.split(";")):
            k, _, v = part.partition("=")
            pairs[k.strip()] = v.strip()
        if name in profiles:
            errs.append(f"profil ganda: {name}")
        profiles[name] = (rating, pairs)
    if not profiles:
        errs.append("profil: kosong")
    return profiles, errs


def validate_profiles(schema, profiles):
    errs = []
    for name, (rating, pairs) in profiles.items():
        if rating not in RATINGS:
            errs.append(f"profil {name}: rating '{rating}' tidak dikenal")
            continue
        for k, v in pairs.items():
            e = schema.get(k)
            if e is None or not valid_value(e, v):
                errs.append(f"profil {name}: {k}={v} tidak valid")
            elif e["caps"] and _idx(e, v) > _idx(e, e["caps"][RATINGS.index(rating)]):
                errs.append(f"profil {name}: {k}={v} melebihi batas rating {rating}")
    return errs


def parse_overrides(text):
    """Return (list[(key, value, lineno)], errors)."""
    out, errs = [], []
    for i, line in enumerate(text.splitlines(), 1):
        if not line.startswith("- ") or ":" not in line:
            continue
        m = re.fullmatch(r"- ([a-z][a-z0-9-]*):\s*(\S+)\s*", line)
        if m:
            out.append((m[1], m[2], i))
        else:
            errs.append(f"SETTINGS.md:{i} baris override tidak valid (format '- kunci: nilai')")
    return out, errs


def load_platform(schema, name):
    """Return ({key: maks}, errors) dari platforms/<name>.md. Wajib bersumber (URL + tanggal)."""
    f = PLATFORMS / f"{name}.md"
    if not re.fullmatch(r"[a-z0-9-]+", name) or not f.is_file():
        return {}, [f"platform tidak dikenal: {name} (berkas platforms/{name}.md tidak ada)"]
    text, errs, caps = f.read_text("utf-8"), [], {}
    src = re.search(r"^- \*\*Sumber[^\n]*?:\*\*\s*(.+)$", text, re.M)
    if not src or not re.search(r"https?://", src[1]) or not re.search(r"\d{4}-\d{2}-\d{2}", src[1]):
        errs.append(f"platform {name}: Sumber wajib berisi URL dan tanggal akses YYYY-MM-DD")
    for k, v in ((m[1], m[2]) for m in re.finditer(r"^- ([a-z][a-z0-9-]*):\s*(\S+)\s*$", _section(text, "Batas"), re.M)):
        e = schema.get(k)
        if e is None or not e["caps"] or not valid_value(e, v):
            errs.append(f"platform {name}: batas tidak valid {k}={v} (hanya kunci konten dewasa bernilai sah)")
        else:
            caps[k] = v
    return caps, errs


def evaluate(schema, profiles, overrides, rating):
    """Return ({key: (value, catatan)}, errors). Batas = yang terendah antara rating dan platform."""
    errs, special, explicit = [], {}, []
    for k, v, i in overrides:
        if k in SPECIAL:
            if k in special:
                errs.append(f"SETTINGS.md:{i} kunci ganda: {k}")
            special[k] = (v, i)
        else:
            explicit.append((k, v, i))
    prof_pairs = {}
    if "profil" in special:
        v, i = special["profil"]
        p = profiles.get(v)
        if p is None:
            errs.append(f"SETTINGS.md:{i} profil tidak dikenal: {v}")
        else:
            if rating in RATINGS and p[0] != rating:
                errs.append(f"SETTINGS.md:{i} profil {v} untuk rating {p[0]}, cerita ini {rating}")
            prof_pairs = p[1]
    pcaps, pname = {}, ""
    if "platform" in special:
        pname, i = special["platform"]
        pcaps, perrs = load_platform(schema, pname)
        errs += [f"SETTINGS.md:{i} {e}" for e in perrs]

    limit = {}  # key -> (maks, sumber)
    for k, e in schema.items():
        if not e["caps"]:
            continue
        if rating in RATINGS:
            limit[k] = (e["caps"][RATINGS.index(rating)], f"rating {rating}")
        if k in pcaps and (k not in limit or _idx(e, pcaps[k]) < _idx(e, limit[k][0])):
            limit[k] = (pcaps[k], f"platform {pname}")

    seen = set()
    for k, v, i in explicit:
        e = schema.get(k)
        if e is None:
            errs.append(f"SETTINGS.md:{i} kunci tidak dikenal: {k}")
        elif k in seen:
            errs.append(f"SETTINGS.md:{i} kunci ganda: {k}")
        elif not valid_value(e, v):
            errs.append(f"SETTINGS.md:{i} nilai tidak valid untuk {k}: {v}")
        elif k in limit and _idx(e, v) > _idx(e, limit[k][0]):
            errs.append(f"SETTINGS.md:{i} {k}={v} melebihi batas {limit[k][1]} (maks {limit[k][0]})")
        seen.add(k)

    over = dict(prof_pairs)
    over.update({k: v for k, v, _ in explicit if k in schema})
    res = {}
    for k, e in schema.items():
        v = over.get(k, e["default"])
        note = ("override" if k in seen else "profil") if k in over else ""
        if k in limit and valid_value(e, v) and _idx(e, v) > _idx(e, limit[k][0]):
            v, note = limit[k][0], f"dipangkas {limit[k][1]}"
        res[k] = (v, note)
    return res, errs
