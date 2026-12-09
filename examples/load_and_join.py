"""Load the policy table and join it to the master table. Run from the repository root: python examples/load_and_join.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from loaders.python.load import load

policy = load("sped_formula_parameters_panel")
master = load("sped_master_panel")[["state", "year", "sped_count_3_21", "state_sped_perpupil"]]
# The policy table names the year fiscal_year and the master table names it year. Both are read as text.
joined = policy.merge(master, left_on=["state", "fiscal_year"], right_on=["state", "year"], how="left", validate="1:1", indicator=True)
assert (joined["_merge"] == "both").all()
print(f"{len(joined)} state-years joined")
print(joined[["state", "fiscal_year", "formula_type", "sped_count_3_21", "state_sped_perpupil"]].head())
