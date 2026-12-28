"""Trace a value of the policy database back to the law. Read only. Requires pandas.

python tools/trace_value.py Ohio 2010 primary_weight_value   one value: how it was settled and changed, the law behind it, the documents
python tools/trace_value.py Ohio 2010                        every column of the state-year, one line each
python tools/trace_value.py Ohio 2010 --programs             the funding programs and payment schedules of the state-year
python tools/trace_value.py OH-0003                          a passage of data/law_text.csv and every entry that rests on it

STATE is a name or a postal code. The year is the fiscal year (2010 is the 2009-10 school year).
Add --full to print long passages whole. The tool prints what the tables record. It does not judge whether a value is right.
"""
import re, sys
from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data"
EVIDENCE = {"VERIFIED_PRIMARY": "printed in a document for this fiscal year",
            "DERIVED": "computed from numbers printed in documents for this fiscal year",
            "CONVENTION": "follows a written coding rule, or comes from a document tied to the year indirectly",
            "BLANK_OK": "blank because the item does not apply in this state and year",
            "NO_RECORD": "blank because no document was found that gives the value",
            "DEFINITION_QUESTION": "blank because the written definitions do not settle the value"}

LINK = {"quoted": "quoted by the database for this value", "cited lines": "stands at the lines cited for this value (linked by program)",
        "same program": "describes a funding program or schedule from which the value is built (linked by program)",
        "found later": "found when the entry was traced after the release", "read with": "needed beside another passage to read the value"}


def read(name):
    return pd.read_csv(DATA / f"{name}.csv", dtype=str, keep_default_na=False)


def short(text, full, n=900):
    return text if full or len(text) <= n else text[:n].rstrip() + " ... (add --full for the rest)"


def excerpt(text, value, full, n=1500):
    """the start of a long passage and, if the value stands further on, the words around it"""
    if full or len(text) <= n: return text
    forms = [value, value.lstrip("0"), f"{float(value):,.2f}", f"{float(value):,.0f}", f"{float(value) + 1:g}", f"{float(value) / 100:g}"] if re.fullmatch(r"\d+(\.\d+)?", value) else []
    for v in dict.fromkeys(forms):
        m = re.search(rf"(?<![\d.,]){re.escape(v)}(?![\d])", text) if len(v) > 1 else None
        if m and m.end() > n: return text[:300].rstrip() + " ... " + text[max(300, m.start() - 600):m.end() + 300].strip() + " ... (add --full for the whole passage)"
        if m: break
    return short(text, full, n)


def show_passage(t, full, value=""):
    print(f"\n  Passage {t.text_id}  (fiscal years {t.fiscal_years})")
    print(f"    Reference: {t.legal_reference}")
    if t.table_title: print(f"    Table: {t.table_title}")
    if t.table_headings: print(f"    Headings: {t.table_headings}")
    print("    Text: " + excerpt(t.text, value, full).replace("\n", "\n          "))
    print(f"    Check of the passage: {short(t.check, full)}")
    print(f"    Documents: {t.source_ids or 'none listed'}")
    if t.links: print(f"    Links: {t.links}")


def show_errors(state, year, column=None):
    """the errors listed in reference/known_errors.csv for the state-year, those of the column first"""
    path = DATA.parent / "reference/known_errors.csv"
    if not path.exists(): return
    e = pd.read_csv(path, dtype=str, keep_default_na=False)
    e = e[(e.state == state) & (e.first_fiscal_year.astype(int) <= int(year)) & (e.last_fiscal_year.astype(int) >= int(year))]
    for r in e[e.column == column].itertuples() if column else []:
        if r.in_the_law.startswith("open. "): print(f"  OPEN QUESTION about this value. In the release: {r.in_the_release}. {r.in_the_law[6:]}.")
        else: print(f"  KNOWN ERROR in this value. In the release: {r.in_the_release}. In the law: {r.in_the_law}.")
    rest = e[e.column != column] if column else e
    if len(rest): print("  Open or known errors in other entries of this state and year:" if column else "\nOpen or known errors in this state and year:")
    for r in rest.itertuples():
        detail = f"Open question. {r.in_the_law[6:]}" if r.in_the_law.startswith("open. ") else f"In the law: {r.in_the_law}"
        print(f"    {r.table} {r.entry}. In the release: {r.in_the_release}. {detail}.")


def show_history(state, year, column):
    """how the stored value changed (reference/value_history.csv)"""
    path = DATA.parent / "reference/value_history.csv"
    if not path.exists(): return
    h = pd.read_csv(path, dtype=str, keep_default_na=False); h = h[(h.state == state) & (h.column == column)]
    covers = lambda t: any(int(a) <= int(year) <= int(b or a) for a, b in re.findall(r"(\d{4})(?:-(\d{4}))?", t))
    h = h[[covers(t) for t in h.fiscal_years]]
    if h.empty: print("  History: the value has not changed since the first version of March 2026.")
    else: print("  History of the stored value:")
    for r in h.itertuples(): print(f"    {r.round} ({r.dates}): {short(r.before, False, 90) or 'blank'} -> {short(r.after, False, 90) or 'blank'}" + (f"  [{r.cause}]" if r.cause else ""))
    if len(h): print(f"    Causes: reference/state_histories/{state.replace(' ', '_')}.md. Rounds: reference/correction_rounds.csv.")


def show_limits(state):
    """the lines of reference/KNOWN_LIMITS.md that name the state, without the table of errors, which known_errors.csv repeats"""
    path = DATA.parent / "reference/KNOWN_LIMITS.md"
    if not path.exists(): return
    name = rf"(?<!West )\b{re.escape(state)}\b" if state == "Virginia" else rf"\b{re.escape(state)}\b"
    lines = [re.sub(r"^- ", "", l.strip()) for l in path.read_text(encoding="utf-8").splitlines() if re.search(name, l) and not re.match(r"\| *" + re.escape(state) + r" *\| *`", l)]
    if lines: print(f"\nreference/KNOWN_LIMITS.md names {state} in these lines (any year or column):")
    for l in lines:
        i = re.search(name, l).start(); print("  - " + ("... " if i > 200 else "") + l[max(0, i - 200):i + 300].strip() + (" ..." if len(l) > i + 300 else ""))


def main(argv):
    full, programs = "--full" in argv, "--programs" in argv
    unknown = [a for a in argv if a.startswith("--") and a not in ("--full", "--programs", "--help")]
    args = [a for a in argv if not a.startswith("--")]
    if unknown or not args or "--help" in argv:
        if unknown: print("unknown option:", " ".join(unknown))
        print(__doc__); return 0 if "--help" in argv else 2
    law = read("law_text"); index = read("law_text_index")
    if len(args) == 1 and re.fullmatch(r"[A-Za-z]{2}-\d{4}", args[0]):
        hit = law[law.text_id == args[0].upper()]
        if hit.empty: print("no passage", args[0]); return 1
        show_passage(next(hit.itertuples()), True)
        rows = index[index.text_id == args[0].upper()]
        print(f"\n  {len(rows)} entries rest on this passage")
        for r in rows.itertuples(): print(f"    {r.fiscal_year}  {r.column or r.item}  {short(r.value, full, 120)}  [{r.table} {r.table_key}; {r.link}]".rstrip())
        return 0
    # the last one or two arguments are the year and the column, so that a state name can have several words
    years = [i for i, a in enumerate(args) if re.fullmatch(r"\d{4}", a)]
    if not years: print("give a fiscal year, for example 2010"); return 2
    if years[0] == 0: print("give the state before the year, for example Ohio 2010"); return 2
    if len(args) > years[0] + 2: print("too many arguments. Give one state, one fiscal year and at most one column"); return 2
    if programs and len(args) > years[0] + 1: print("--programs takes a state and a year without a column"); return 2
    state, year, column = " ".join(args[:years[0]]), args[years[0]], (args[years[0] + 1:] or [""])[0]
    codes = pd.read_csv(DATA.parent / "crosswalks/state_codes.csv", dtype=str, keep_default_na=False)
    state = {p.lower(): n for p, n in zip(codes.state_postal, codes.state_name)}.get(state.lower(), state)
    panel = read("sped_formula_parameters_panel"); panel["_s"] = panel.state.str.lower()
    row = panel[(panel._s == state.lower()) & (panel.fiscal_year == year)]
    if row.empty: print(f"no row for {state!r} in fiscal {year}. States are the 50 states and the District of Columbia, fiscal 1995 to 2025"); return 1
    row = row.iloc[0]; state = row.state
    cells = read("cell_verification"); cells = cells[(cells.state == state) & (cells.fiscal_year == year)].set_index("column")
    links = index[(index.state == state) & (index.fiscal_year == year)]; law = law.set_index("text_id", drop=False)
    if programs:
        for title, table in (("Funding programs", "funded_channels"), ("Payment schedules", "schedule_entries")):
            t = read(table); t = t[(t.state == state) & (t.fy_start.astype(int) <= int(year)) & (t.fy_end.astype(int) >= int(year))]
            print(f"\n{title} of {state} in fiscal {year}")
            key = "channel_id" if table == "funded_channels" else "schedule_id"
            for k, g in t.groupby(key, sort=False):
                ids = ", ".join(sorted(x for x in links[(links.table == table) & (links.table_key == k)].text_id if x)) or "no passage"
                if table == "funded_channels":
                    for r in g.itertuples(): print(f"  {k}  {r.channel_name}  | paid by: {r.component} | funded: {r.funded} | {r.main_or_overlay} | law: {ids}")
                else:
                    print(f"  {k}  | law: {ids}")
                    for r in g.itertuples(): print(f"      {r.entry_label}: {r.value or 'blank'} {r.unit}")
            if t.empty: print("  none recorded")
        show_errors(state, year); show_limits(state); return 0
    if not column:
        print(f"{state}, fiscal {year}")
        for c in cells.index:
            v = cells.loc[c]; n = links[(links.column == c) & (links.text_id != "")].text_id.nunique()
            print(f"  {c}: {short(row.get(c, ''), full, 110) or 'blank'}  | {EVIDENCE.get(v.evidence_class, v.evidence_class)} | passages: {n}")
        print("\nAdd a column name to see the law behind one value, or --programs for the funding programs."); show_errors(state, year); show_limits(state); return 0
    column = {c.lower(): c for c in panel.columns}.get(column.lower(), column)
    if column not in panel.columns: print(f"no column {column!r} in sped_formula_parameters_panel. Columns with evidence: {', '.join(cells.index)}"); return 1
    print(f"{state}, fiscal {year}, {column}: {row[column] or 'blank'}")
    show_errors(state, year, column)
    if column in cells.index:
        v = cells.loc[column]
        print(f"  Evidence: {EVIDENCE.get(v.evidence_class, '')} ({v.evidence_class})\n  Status: {v.status}")
        if v.note: print(f"  Note: {short(v.note, full)}")
        cited = {}
        for i, l in zip(v.source_ids.split(";"), v.source_locations.split(";") + [""] * v.source_ids.count(";")):
            if i.strip(): cited.setdefault(i.strip(), []).append(l.strip())
        for i, l in cited.items(): print(f"  Document cited: {i}, lines {', '.join(dict.fromkeys(x for x in l if x)) or 'not recorded'}")
    else: print("  cell_verification has no row for this column. Columns with evidence: " + ", ".join(cells.index))
    if not row[column]:
        a = read("annual_applicability"); a = a[(a.state == state) & (a.fiscal_year == year) & (a.column == column)]
        for r in a.itertuples(): print(f"  Applies in this year: {dict([('1', 'yes'), ('0', 'no')]).get(r.applies, r.applies or 'not recorded')}. Reason for the blank: {r.blank_reason or 'not recorded'}")
    if column in cells.index: show_history(state, year, column)
    mine = links[links.column == column]
    for n in dict.fromkeys(x for x in mine.note if x): print(f"  About the passage: {n}")
    for t in dict.fromkeys(x for x in mine.text_id if x):
        how = "; ".join(LINK.get(k, k) for k in dict.fromkeys(mine[mine.text_id == t].link))
        show_passage(law.loc[t], full, row[column]); print(f"    Link: {how}")
    if not (mine.text_id != "").any(): print("  No passage of data/law_text.csv is linked to this value.")
    show_limits(state)
    return 0


if __name__ == "__main__":
    try: sys.exit(main(sys.argv[1:]))
    except BrokenPipeError: sys.exit(0)
