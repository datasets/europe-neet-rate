"""Build data/ from archive/: young people neither in work nor in education or training, by country, year and sex.
    python3 scripts/build.py        (standard library only)
"""
import csv, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
NAMES = {"EU27_2020": "European Union"}
SEX = {"T": "all", "F": "women", "M": "men"}
DIMS = ["freq", "sex", "age", "training", "wstatus", "unit", "geo", "time"]
FIXED = {"freq": ["A"], "age": ["Y15-29"], "training": ["NO_FE_NO_NFE"], "unit": ["PC"]}


def stop(msg):
    raise SystemExit("build: " + msg)


d = json.load(open(ROOT / "archive" / "edat_lfse_20.json"))
if d["id"] != DIMS:
    stop(f"the table's layout has changed: {d['id']}")
codes = {k: list(v["category"]["index"]) for k, v in d["dimension"].items()}
for k, want in FIXED.items():
    if codes[k] != want:
        stop(f"{k} is {codes[k]}, not {want}")
if set(codes["sex"]) != set(SEX) or not {"NEMP", "UNE", "INAC", "WANT"} <= set(codes["wstatus"]):
    stop("the sex or labour status codes have changed")
if set(d["status"].values()) - {"b", "u", "d", "bu", "bd", "du", "bdu"}:
    stop(f"new flags: {set(d['status'].values())}")
labels = d["dimension"]["geo"]["category"]["label"]
val, flag = {}, {}
for i in set(d["value"]) | set(d["status"]):
    n, key = int(i), []
    for k, s in zip(reversed(d["id"]), reversed(d["size"])):
        key.append(codes[k][n % s])
        n //= s
    y, geo, _, status, _, _, sex, _ = key
    val[geo, int(y), sex, status], flag[geo, int(y), sex, status] = d["value"].get(i), d["status"].get(i, "")

rows = []
name = lambda g: NAMES.get(g, labels[g])
for g, y, s in sorted({k[:3] for k in val}, key=lambda k: (name(k[0]), k[1], list(SEX).index(k[2]))):
    v = {w: val.get((g, y, s, w)) for w in ("NEMP", "UNE", "INAC", "WANT")}
    f = {w: flag.get((g, y, s, w), "") for w in v}
    if any(x is not None and not 0 <= x <= 100 for x in v.values()):
        stop(f"{g} {y} {s}: not a percentage: {v}")
    if None not in (v["NEMP"], v["UNE"], v["INAC"]) and abs(v["NEMP"] - v["UNE"] - v["INAC"]) > 0.21:
        stop(f"{g} {y} {s}: unemployed and outside the labour force don't add up: {v}")
    rows.append([name(g), g, y, SEX[s], *["" if x is None else x for x in v.values()],
                 "yes" if "b" in f["NEMP"] else "no",
                 "yes" if "u" in f["NEMP"] else "breakdown" if any("u" in x for x in f.values()) else "no",
                 "yes" if "d" in f["NEMP"] else "no"])
last = max(r[2] for r in rows)
if len({r[1] for r in rows}) != 36:
    stop("countries are missing")
if len({r[1] for r in rows if r[2] == last and r[4] != ""}) < 30:
    stop(f"fewer than 30 places have a figure for {last}")
for g in {r[1] for r in rows}:
    a = {(r[2], r[3]): r[4] for r in rows if r[1] == g and r[4] != ""}
    for (y, s), x in a.items():
        if s == "all" and (y, "men") in a and (y, "women") in a and not min(a[y, "men"], a[y, "women"]) - .11 <= x <= max(a[y, "men"], a[y, "women"]) + .11:
            stop(f"{g} {y}: the total is outside the range of men and women")
(ROOT / "data").mkdir(exist_ok=True)
with open(ROOT / "data" / "young-people-not-in-work-or-study.csv", "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["country", "country_code", "year", "sex", "percent", "unemployed_percent", "outside_labour_force_percent",
                "would_like_to_work_percent", "series_break", "low_reliability", "different_definition"])
    w.writerows(rows)
print(len(rows), "rows,", len({r[1] for r in rows}), "places,", min(r[2] for r in rows), "to", last)
