"""Step 3. Check the built files. Run from the repository's top folder:  python scripts/3_check.py"""
import csv, json, sys

bad = []
def need(ok, msg):
    if not ok:
        bad.append(msg)

version = open("VERSION").read().strip()
lib = json.load(open("agent/cards.json", encoding="utf-8"))
index = list(csv.DictReader(open("index.csv", encoding="utf-8")))
m2h = {r["mouse"]: r["human"] for r in csv.DictReader(open("reference/mouse_to_human.csv", encoding="utf-8"))}
ids = [c["id"] for c in lib["sets"]]
need(len(ids) == len(set(ids)), "an ID is used twice")
need(len({c["name"] for c in lib["sets"]}) == len(ids), "a name is used twice")
files = {}
for sp in ("mouse", "human"):
    for line in open(f"{sp}/EASY-Pickings.{sp}.v{version}.gmt", encoding="utf-8"):
        p = line.rstrip("\n").split("\t")
        files[p[0]] = p[2:]
need(set(files) == {c["name"] for c in lib["sets"]}, "the gene set files and the cards list different sets")
for c in lib["sets"]:
    n = c["name"]
    g = files.get(n, [])
    bg = set(open(c["background"], encoding="utf-8").read().split())
    need(g == c["genes"], f"{n}: genes differ between the file and the card")
    need(len(g) == len(set(g)), f"{n}: a gene is listed twice")
    need(10 <= len(g) <= 500, f"{n}: {len(g)} genes, outside 10 to 500")
    need(set(g) <= bg, f"{n}: a gene is missing from the background")
    need(not c.get("held_back"), f"{n}: held back but released")
    for k in ("question", "means", "other_causes", "cannot_tell", "confirm", "pmid", "repeat"):
        need(c.get(k), f"{n}: the card has no {k}")
    if c["species"] == "human" and c["measured_in"] == "mouse":
        need(n.endswith("_FROM_MOUSE"), f"{n}: converted from mouse but not named so")
        mouse = next(x for x in lib["sets"] if x["id"] == c["converted_from"])
        need(set(g) == {m2h[x] for x in mouse["genes"] if m2h.get(x)}, f"{n}: does not match its mouse set")
need({r["id"] for r in index if r["in_gene_set_file"] == "yes"} == set(ids), "index.csv does not match the cards")
# Time patterns: every gene follows the course its set is named for, and no gene is in two of these sets
for study in {c["study"] for c in lib["sets"] if c.get("time_pattern")}:
    tab = {r["gene"]: r for r in csv.DictReader(open(f"studies/{study}/results/time_patterns.csv", encoding="utf-8"))}
    timed = [c for c in lib["sets"] if c.get("time_pattern") and c["study"] == study and c["species"] == c["measured_in"]]
    for c in timed:
        code = c["time_pattern"]["code"]
        need(all(code in (tab[g]["pattern"], tab[g]["shape"]) and tab[g]["set"] == c["id"] for g in c["genes"]), f"{c['name']}: a gene does not follow this course")
    every = [g for c in timed for g in c["genes"]]
    need(len(every) == len(set(every)), f"{study}: a gene is in two time pattern sets")
for sp in ("mouse", "human"):
    names = [c["name"] for c in lib["sets"] if c["species"] == sp]
    pairs = [l.rstrip("\n").split("\t") for l in open(f"exports/EASY-Pickings.{sp}.tsv", encoding="utf-8")][1:]
    for n in names:
        need([g for t, g in pairs if t == n] == files[n], f"exports: genes of {n} differ from the gene set file")
    for app, width in (("EASY", 3), ("PATH-SURVEYOR", 4)):
        cat = [l.rstrip("\n").split("\t") for l in open(f"exports/EASY-Pickings.{sp}.categories_{app}.txt", encoding="utf-8")]
        need(all(len(r) == width for r in cat) and [r[-1] for r in cat[1:]] == names, f"exports: the {sp} category table for {app} is wrong")
print("\n".join("PROBLEM: " + b for b in bad) or f"All checks passed: {len(ids)} sets")
sys.exit(bool(bad))
