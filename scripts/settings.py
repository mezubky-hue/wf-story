"""Pustaka pengaturan: parse skema settings/global.md, validasi override, hitung nilai efektif."""
import re
from pathlib import Path

RATINGS = ["SU", "13+", "17+", "21+"]
GLOBAL = Path(__file__).resolve().parent.parent / "settings" / "global.md"


def _cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def parse_schema(path=GLOBAL):
    """Return (schema, errors). schema[key] = dict(default, options|None, lo, hi, caps|None)."""
    text = Path(path).read_text("utf-8")
    m = re.search(r"^## Skema\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    schema, errs = {}, []
    for line in (m.group(1) if m else "").splitlines():
        if not line.startswith("|") or re.fullmatch(r"\|[\s:\-|]+\|?", line.strip()):
            continue
        c = _cells(line)
        if c[0] == "Kunci":
            continue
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


def validate_schema(schema):
    errs = []
    for k, e in schema.items():
        if not valid_value(e, e["default"]):
            errs.append(f"skema {k}: default '{e['default']}' tidak valid")
        if e["caps"] is None:
            continue
        if e["options"] is None or len(e["caps"]) != 4 or any(x not in e["options"] for x in e["caps"]):
            errs.append(f"skema {k}: kolom Maks harus 4 nilai dari Pilihan")
            continue
        idx = [e["options"].index(x) for x in e["caps"]]
        if idx != sorted(idx):
            errs.append(f"skema {k}: Maks harus tidak menurun dari SU ke 21+")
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


def check_overrides(schema, overrides, rating):
    errs, seen = [], set()
    for k, v, i in overrides:
        e = schema.get(k)
        if e is None:
            errs.append(f"SETTINGS.md:{i} kunci tidak dikenal: {k}")
        elif k in seen:
            errs.append(f"SETTINGS.md:{i} kunci ganda: {k}")
        elif not valid_value(e, v):
            errs.append(f"SETTINGS.md:{i} nilai tidak valid untuk {k}: {v}")
        elif e["caps"] and rating in RATINGS and e["options"].index(v) > e["options"].index(e["caps"][RATINGS.index(rating)]):
            errs.append(f"SETTINGS.md:{i} {k}={v} melebihi batas rating {rating} (maks {e['caps'][RATINGS.index(rating)]})")
        seen.add(k)
    return errs


def effective(schema, overrides, rating):
    """Return {key: (value, note)}; note: '', 'override', atau 'dipangkas rating'."""
    over = {k: v for k, v, _ in overrides}
    res = {}
    for k, e in schema.items():
        v, note = over.get(k, e["default"]), "override" if k in over else ""
        if e["caps"] and rating in RATINGS:
            cap = e["caps"][RATINGS.index(rating)]
            if e["options"].index(v) > e["options"].index(cap):
                v, note = cap, "dipangkas rating"
        res[k] = (v, note)
    return res
