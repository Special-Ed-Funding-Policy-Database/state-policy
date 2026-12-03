"""Check this repository against MANIFEST.csv and datapackage.json. Read only. Requires pandas and pyarrow.

python tools/verify_release.py           checks every committed file: MANIFEST.csv lists it with the right
                                         size and SHA-256, every table has the rows and columns MANIFEST.csv
                                         states, and every table matches datapackage.json (column names,
                                         number and integer fields, and, where datapackage.json declares
                                         one, a unique, nonblank primary key); a table stored in data/ in
                                         two formats must hold the same cells in both
python tools/verify_release.py --strict  also requires every release file in release_assets/, checks it the
                                         same way, and checks that it has the same cells as the table in data/
                                         It also requires the attachments, resources and keys of the fixed list
                                         tools/required.json, so a file and its MANIFEST.csv row cannot be
                                         removed together.
Exempt folders: files in docs/, loaders/ and examples/ are not listed in MANIFEST.csv,
because they may change between releases, and this script does not check them.
Exit status 0 means every check passed.
"""
import csv, hashlib, json, re, sys, zipfile
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
strict = "--strict" in sys.argv
if "-h" in sys.argv or "--help" in sys.argv: print(__doc__); sys.exit(0)
UNLISTED = ("docs", "loaders", "examples", ".git")
bad = []
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()
def frame(p):
    if p.suffix == ".parquet":
        d = pd.read_parquet(p); return d.astype(object).where(d.notna(), "").astype(str)
    if p.name.endswith(".zip"):
        z = zipfile.ZipFile(p)
        if len(z.namelist()) != 1: bad.append(f"{p.name}: ZIP must hold one CSV file")
        return pd.read_csv(z.open(z.namelist()[0]), dtype=str, keep_default_na=False)
    return pd.read_csv(p, dtype=str, keep_default_na=False, compression="infer")
for rel in ("MANIFEST.csv", "datapackage.json", "tools/required.json"):
    if not (ROOT / rel).is_file(): bad.append(f"missing: {rel}")
if bad:
    for b in bad: print("FAIL", b)
    print("verify_release:", f"{len(bad)} failure(s)"); sys.exit(1)
rows = list(csv.DictReader(open(ROOT / "MANIFEST.csv", encoding="utf-8", newline="")))
listed = {r["repo_path"]: r for r in rows}
if len(listed) != len(rows): bad.append("MANIFEST.csv lists a path twice")
for p in sorted(ROOT.rglob("*")):
    rel = p.relative_to(ROOT).as_posix()
    if p.is_file() and rel != "MANIFEST.csv" and rel.split("/")[0] not in UNLISTED and rel not in listed:
        bad.append(f"file not in MANIFEST.csv: {rel}")
frames = {}
for r in rows:
    p = ROOT / r["repo_path"]
    if not p.exists():
        if strict or not r["repo_path"].startswith("release_assets/"): bad.append(f"missing: {r['repo_path']}")
        continue
    if str(p.stat().st_size) != r["bytes"] or sha(p) != r["sha256"]: bad.append(f"size or hash differs: {r['repo_path']}")
    is_table = r["repo_path"].endswith((".csv", ".csv.gz", ".parquet", ".csv.zip"))
    if is_table and not (r["rows"] and r["columns"]): bad.append(f"{r['repo_path']}: MANIFEST.csv gives no rows and columns for a table")
    if is_table:
        d = frames[r["repo_path"]] = frame(p)
        if (str(len(d)), str(len(d.columns))) != (r["rows"], r["columns"]):
            bad.append(f"{r['repo_path']}: {len(d)} rows x {len(d.columns)} columns, MANIFEST.csv says {r['rows']} x {r['columns']}")
pkg = json.loads((ROOT / "datapackage.json").read_text(encoding="utf-8"))
NUM = re.compile(r"[-+]?(?:[0-9]+\.?[0-9]*|\.[0-9]+)(?:[eE][-+]?[0-9]+)?")
INT = re.compile(r"[-+]?[0-9]+")
def check_schema(name, d, res):
    if [f["name"] for f in res["schema"]["fields"]] != list(d.columns): bad.append(f"{name}: columns differ from datapackage.json"); return
    for f in res["schema"]["fields"]:
        pat = {"number": NUM, "integer": INT}.get(f.get("type", "string"))
        if pat is None: continue
        v = d[f["name"]]; v = v[v != ""]
        badv = v[~v.str.fullmatch(pat)]
        if f.get("type") == "number" and not len(badv):
            import math
            badv = v[~v.map(lambda x: math.isfinite(float(x)))]  # e.g. 1e999 overflows to inf
        if len(badv): bad.append(f"{name}.{f['name']}: {len(badv)} values are not {f['type']}, e.g. {badv.iloc[0]!r}")
    key = res["schema"].get("primaryKey")
    if key:
        k = d[key]
        if (k == "").any().any(): bad.append(f"{name}: blank primary key value")
        if k.duplicated().any(): bad.append(f"{name}: primary key {key} is not unique")
for res in pkg["resources"]:
    if res["path"] not in listed: bad.append(f"datapackage resource not in MANIFEST.csv: {res['path']}"); continue
    base = frames.get(res["path"])
    if base is None: continue  # the missing file is reported above
    check_schema(res["name"], base, res)
    for p in sorted((ROOT / "release_assets").glob(res["name"] + ".*")):
        rel = p.relative_to(ROOT).as_posix()
        if not strict: continue
        d = frames.get(rel)
        if d is None: d = frame(p)
        check_schema(rel, d, res)
        if list(d.columns) != list(base.columns) or len(d) != len(base) or not (d.values == base.values).all():
            bad.append(f"{res['name']}: {p.name} differs from {res['path']}")
if strict:
    req = json.loads((ROOT / "tools/required.json").read_text(encoding="utf-8"))
    for rel in req["attachments"]:
        if rel not in listed: bad.append(f"required attachment not in MANIFEST.csv: {rel}")
        if not (ROOT / rel).is_file(): bad.append(f"required attachment missing: {rel}")
    for rel in sorted(r for r in listed if r.startswith("release_assets/") and r not in req["attachments"]): bad.append(f"attachment not in tools/required.json: {rel}")
    have = {r["name"]: (r["path"], r["schema"].get("primaryKey")) for r in pkg["resources"]}
    want = {r["name"]: (r["path"], r["primaryKey"]) for r in req["resources"]}
    for n in sorted(set(have) | set(want)):
        if have.get(n) != want.get(n): bad.append(f"resource {n}: datapackage.json has {have.get(n)}, tools/required.json has {want.get(n)}")
# a table stored in data/ in two formats: both copies hold the same cells
by_table = {}
for rel in frames:
    if rel.startswith("data/"): by_table.setdefault(rel.split("/")[-1].split(".")[0], []).append(rel)
for t, rels in by_table.items():
    for rel in rels[1:]:
        x, y = frames[rels[0]], frames[rel]
        if list(x.columns) != list(y.columns) or len(x) != len(y) or not (x.values == y.values).all():
            bad.append(f"{t}: {rel} differs from {rels[0]}")
for b in bad: print("FAIL", b)
print("verify_release:", "PASS" if not bad else f"{len(bad)} failure(s)")
sys.exit(1 if bad else 0)
