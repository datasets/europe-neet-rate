"""Print the figures quoted in README.md and the chart titles, from data/.
    python3 scripts/facts.py
"""
import csv, pathlib

rows = list(csv.DictReader(open(pathlib.Path(__file__).resolve().parent.parent / "data" / "young-people-not-in-work-or-study.csv")))
D = {(r["country"], int(r["year"]), r["sex"]): r for r in rows}
EU, last = "European Union", max(int(r["year"]) for r in rows)
num = lambda c, y, s="all", f="percent": float(D[c, y, s][f]) if (c, y, s) in D and D[c, y, s][f] else None
C = sorted({c for c, _, _ in D} - {EU})
OUT = {"Iceland", "Norway", "Switzerland", "Bosnia and Herzegovina", "Montenegro", "North Macedonia", "Serbia", "Türkiye"}
M = [c for c in C if c not in OUT]
print(len(rows), "rows;", len(C), "countries;", len(M), "EU members; to", last)
print("latest, %:", sorted(((num(c, last), c) for c in C), reverse=True))
print("EU by year:", [(y, num(EU, y)) for y in range(2002, last + 1)])
print("Italy by year:", [(y, num("Italy", y)) for y in range(2000, last + 1)])
broken = {c for c in C for y in range(2022, last + 1) if D[c, y, "all"]["series_break"] == "yes"}
print("break after 2021:", sorted(broken))
print("change 2021 to", last, "in points, no later break:", sorted((round(num(c, last) - num(c, 2021), 1), c) for c in C if c not in broken))
print("change 2021 to", last, "in points, later break:", sorted((round(num(c, last) - num(c, 2021), 1), c) for c in broken))
print("EU members at 9% or less:", [c for c in M if num(c, last) <= 9])
print("women, men:", [(c, num(c, last, "women"), num(c, last, "men")) for c in [EU, "Czechia", "Romania", "Türkiye", "Poland", "Estonia"]])
print("women higher:", sum(num(c, last, "women") > num(c, last, "men") for c in C), "of", len(C), "; not:", [c for c in C if num(c, last, "women") <= num(c, last, "men")])
print("EU parts:", {f: num(EU, last, "all", f) for f in ("percent", "unemployed_percent", "outside_labour_force_percent", "would_like_to_work_percent")})
print("would like to work, share of the group:", sorted(((round(100 * num(c, last, "all", "would_like_to_work_percent") / num(c, last)), c) for c in [EU] + C), reverse=True))
print("Türkiye women, men:", [(y, num("Türkiye", y, "women"), num("Türkiye", y, "men")) for y in range(2006, last + 1)])
print("Romania:", [(y, num("Romania", y)) for y in range(2018, last + 1)], "Switzerland:", [(y, num("Switzerland", y)) for y in range(2019, last + 1)], "Netherlands:", [(y, num("Netherlands", y)) for y in range(2019, last + 1)])
print("first year:", sorted((min(y for k, y, s in D if k == c and num(k, y, s) is not None), c) for c in C + [EU]))
print("low reliability:", {(r["country"], r["low_reliability"]) for r in rows if r["low_reliability"] != "no"}, "; different definition:", {(r["country"], r["year"]) for r in rows if r["different_definition"] == "yes"})
print("blank percent:", [(r["country"], r["year"], r["sex"]) for r in rows if not r["percent"]])
