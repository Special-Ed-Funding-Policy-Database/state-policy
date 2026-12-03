"""Load a table of this repository with its key checked. Requires pandas (and pyarrow for Parquet files).

    from loaders.python.load import load
    df = load("TABLE_NAME", numeric=True)

The table names are the resource names in datapackage.json. Blank cells stay "" as text, or become NaN when
numeric=True. They never become zero.
"""
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]


def load(table: str, numeric: bool = False) -> pd.DataFrame:
    resources = json.loads((ROOT / "datapackage.json").read_text(encoding="utf-8"))["resources"]
    match = [r for r in resources if r["name"] == table]
    if len(match) != 1:
        raise KeyError(f"no table named {table} in datapackage.json")
    res = match[0]
    path = ROOT / res["path"]
    if res.get("format") == "parquet":
        df = pd.read_parquet(path)
        df = df.astype(object).where(df.notna(), "").astype(str)
    else:
        df = pd.read_csv(path, dtype=str, keep_default_na=False, compression="infer")
    key = res["schema"].get("primaryKey")
    if key and ((df[key] == "").any(axis=1).any() or df.duplicated(key).any()):
        raise ValueError(f"{table}: key {key} has a blank or a duplicate")
    if numeric:
        for f in res["schema"]["fields"]:
            if f["type"] in ("integer", "number"):
                col = df[f["name"]]
                df[f["name"]] = pd.to_numeric(col.mask(col == ""), errors="raise")
    return df
