"""Add new studies and rebuild the whole EASY-Pickings database.

1. In EASY-Highlite, open the "Add to EASY-Pickings" tab and save the study file.
2. Put the file, as it is, into the new_studies folder.
3. Run this:  python3 update.py        (on a Mac you can double-click update.command)
4. Look at the changes in GitHub Desktop, then commit and push.

python3 update.py --check   says what would be added and changes nothing.
With nothing in new_studies it rebuilds everything, for example after you edit a card in a study.json.
Needs Python 3.9 or later, nothing else. If anything is wrong, no file is changed.
"""
import csv, datetime, filecmp, gzip, io, json, math, os, re, shutil, subprocess, sys, tempfile, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
INBOX = os.path.join(HERE, "new_studies")
KEEP = {"study.json", "all_comparisons.csv", "methods.txt"}      # the only files read from a study
COLUMNS = ["comparison", "experiment", "gene", "uniprot", "name_in_paper", "same_peptides_as", "log2FC", "mean_log2", "t", "P", "FDR"]
SKIP = {"README.md", ".DS_Store", ".gitkeep", "Thumbs.db"}
LIMIT = 100_000_000


class Problem(Exception):
    pass


def need(ok, text):
    if not ok:
        raise Problem(text)


def read_item(path):
    """The three known files of a study, from a zip file or a folder. Anything else in it is ignored."""
    found = {}
    if os.path.isdir(path):
        for folder, _, files in os.walk(path):
            for f in files:
                if f in KEEP:
                    need(f not in found, f"holds {f} twice")
                    full = os.path.join(folder, f)
                    need(os.path.getsize(full) < LIMIT, f"{f} is over 100 MB")
                    found[f] = open(full, "rb").read()
    else:
        need(zipfile.is_zipfile(path), "is not a zip file or a folder. Use the file as EASY-Highlite saved it")
        with zipfile.ZipFile(path) as z:
            for i in z.infolist():
                f = i.filename.rsplit("/", 1)[-1]
                if f in KEEP and "__MACOSX" not in i.filename:
                    need(f not in found, f"holds {f} twice")
                    need(i.file_size < LIMIT, f"{f} is over 100 MB")
                    found[f] = z.read(i)
    need("study.json" in found and "all_comparisons.csv" in found, "has no study.json and all_comparisons.csv, so it is not a study file from EASY-Highlite")
    return {k: v.decode("utf-8-sig") for k, v in found.items()}


def check_item(files):
    try:
        S = json.loads(files["study.json"])
    except ValueError:
        raise Problem("study.json can't be read")
    need(isinstance(S, dict), "study.json can't be read")
    text = lambda k: isinstance(S.get(k), str) and S[k].strip()
    for k in ("study", "citation", "data", "species", "cells", "molecule", "method", "topic"):
        need(text(k), f"study.json has no {k}")
    need(re.fullmatch(r"[a-z][a-z0-9_]{2,40}", S["study"]), "the study name may hold only small letters, digits and _")
    need(S["species"] in ("mouse", "human"), "the species must be mouse or human")
    S["pmid"] = str(S.get("pmid") or "")
    need(re.fullmatch(r"\d{0,9}", S["pmid"]), "the PMID must be a number")
    need(S["pmid"] or re.search(r"\b(GSE|SRP|ERP|DRP|PXD|MSV|E-MTAB-|phs)\d+", S["data"]), "there is no PMID and no public data number, such as GSE12345")
    R = S.get("rule") or {}
    need(R == {"fdr": 0.05, "fold": 1.5, "largest_set": 200, "smallest_set": 10}, "the study doesn't use the rule of this library (FDR 5%, 1.5-fold, 10 to 200 genes)")
    rows = list(csv.DictReader(io.StringIO(files["all_comparisons.csv"])))
    need(rows and list(rows[0]) == COLUMNS, "all_comparisons.csv doesn't have the expected columns")
    by = {}
    for r in rows:
        g = r["gene"].strip()
        need(g and "\t" not in g, "a row has no gene name")
        c = by.setdefault(r["comparison"], {})
        need(g not in c, f"{g} is listed twice in {r['comparison']}")
        c[g] = r
        for k in ("log2FC", "P", "FDR"):
            try:
                v = float(r[k]) if r[k] not in ("", "NA") else 0.0
            except ValueError:
                raise Problem(f"{g} has a {k} that is not a number: {r[k]}")
            need(math.isfinite(v) and (k == "log2FC" or 0 <= v <= 1), f"{g} has an impossible {k}: {r[k]}")
    genes = {g for c in by.values() for g in c}
    letters = [g for g in genes if re.fullmatch(r"[A-Za-z][A-Za-z0-9-]+", g)]
    small = sum(any(x.islower() for x in g) for g in letters) / max(1, len(letters))
    need(small > 0.5 if S["species"] == "mouse" else small < 0.5, f"the gene names don't look like {S['species']} genes")
    need(isinstance(S.get("sets"), list) and S["sets"], "the study has no gene sets")
    names = set()
    for s in S["sets"]:
        need(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_]{4,110}", s.get("name", "")), f"a set name may hold only letters, digits and _: {s.get('name')}")
        need(s["name"] not in names, f"{s['name']} is listed twice")
        names.add(s["name"])
        need(s.get("question") and s.get("kind"), f"{s['name']} has no question or kind")
        if "pattern" in s or "shape" in s:
            C = S.get("time_course") or {}
            need(all(c in by for c in C.get("steps", []) + C.get("from_start", [])) and C.get("steps"), f"{s['name']}: the time course is incomplete")
        else:
            need(s.get("comparison") in by and s["comparison"] in (S.get("groups") or {}) and s.get("direction") in ("up", "down"), f"{s['name']}: its comparison is missing")
    return S, rows


def put(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def merge(root, S, rows, methods):
    """Put a checked study into studies/. Returns (new sets, was the study new), or None if it is all there already."""
    folder = os.path.join(root, "studies", S["study"])
    file, data = os.path.join(folder, "study.json"), os.path.join(folder, "results", "all_comparisons.csv")
    every = []
    for d in sorted(os.listdir(os.path.join(root, "studies"))):
        p = os.path.join(root, "studies", d, "study.json")
        if os.path.exists(p):
            every.append(json.load(open(p, encoding="utf-8")))
    taken = {s["name"]: O["study"] for O in every for s in O["sets"]}
    top = max([s["number"] for O in every for s in O["sets"]] or [0])
    fresh = [s for s in S["sets"] if s["name"] not in taken]
    for s in S["sets"]:
        need(taken.get(s["name"], S["study"]) == S["study"], f"a set called {s['name']} is already in study {taken.get(s['name'])}")
    old, new = next((O for O in every if O["study"] == S["study"]), None), not os.path.exists(file)
    if old:
        need(old.get("pmid", "") == S["pmid"], f"studies/{S['study']} is another paper (PMID {old.get('pmid')}). Give this study another short name")
        for k in ("species", "molecule"):
            need(old[k] == S[k], f"studies/{S['study']} holds {old[k]} data and this is {S[k]}. Give this study another short name, such as {S['study']}_{re.sub('[^a-z0-9]', '', S[k].lower())}")
        with open(data, newline="", encoding="utf-8") as f:
            have = {}
            for r in csv.DictReader(f):
                have.setdefault(r["comparison"], {})[r["gene"]] = (r["log2FC"], r["P"])
        mine = {}
        for r in rows:
            mine.setdefault(r["comparison"], {})[r["gene"]] = (r["log2FC"], r["P"])
        for c in set(mine) & set(have):
            need(mine[c] == have[c], f"the comparison {c} is already in the library with other numbers. A published comparison can't be replaced. To add yours too, change \"Short name used in the set names\" in EASY-Highlite")
        if not fresh and not set(mine) - set(have):
            return None
        need(not (old.get("time_course") and S.get("time_course")) or old["time_course"] == S["time_course"], f"studies/{S['study']} has another time course already. Give this study another short name")
        rows = [r for r in rows if r["comparison"] not in have]
        used = {r["experiment"] for r in csv.DictReader(open(data, newline="", encoding="utf-8"))}
        for r in rows:                      # each addition keeps its own list of measured genes
            k = 2
            name = r["experiment"]
            while name in used:
                name = f"{r['experiment']}_{k}"
                k += 1
            r["experiment"] = name
        old["groups"] = {**old.get("groups", {}), **(S.get("groups") or {})}
        if S.get("time_course"):
            old["time_course"] = S["time_course"]
        for s in fresh:                     # what was said about the whole study belongs to these sets only
            s["cautions"] = (S.get("cautions") or []) + (s.get("cautions") or [])
    study = old or {**S, "sets": []}
    for s in fresh:
        top += 1
        study["sets"].append({"number": top, **{k: v for k, v in s.items() if k not in ("number", "size")}})
    study.setdefault("status", "draft")
    study.setdefault("version", 1)
    put(file, json.dumps(study, indent=2, ensure_ascii=False) + "\n")
    out = io.StringIO()
    w = csv.DictWriter(out, COLUMNS, lineterminator="\n", quoting=csv.QUOTE_MINIMAL)
    if new:
        w.writeheader()
    w.writerows(rows)
    os.makedirs(os.path.dirname(data), exist_ok=True)
    with open(data, "a", encoding="utf-8", newline="") as f:
        f.write(out.getvalue())
    if methods:
        p = os.path.join(folder, "methods.txt")
        put(p, (open(p, encoding="utf-8").read() + "\n\n" if os.path.exists(p) else "") + methods.strip() + "\n")
    return fresh, new


def run(root, script):
    r = subprocess.run([sys.executable, "-B", os.path.join("scripts", script)], cwd=root, capture_output=True, text=True, encoding="utf-8", env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    need(r.returncode == 0, f"{script} stopped:\n{(r.stdout + r.stderr).strip()[-3000:]}")
    return r.stdout.strip()


def same(a, b):
    """Equal files. Packed files are compared by what they hold, since each Python packs a little differently."""
    if a.endswith(".RData"):
        with gzip.open(a) as x, gzip.open(b) as y:
            return x.read() == y.read()
    return filecmp.cmp(a, b, shallow=False)


def block(text, name, body):
    a, b = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    return re.sub(re.escape(a) + ".*?" + re.escape(b), lambda _: f"{a}\n{body}\n{b}", text, flags=re.S)


def readme(root, version):
    """Keep the counts, file names and study list of the README up to date."""
    path = os.path.join(root, "README.md")
    t = open(path, encoding="utf-8").read()
    cards = json.load(open(os.path.join(root, "agent", "cards.json"), encoding="utf-8"))["sets"]
    n = {s: sum(c["species"] == s for c in cards) for s in ("mouse", "human")}
    studies = {}
    for c in cards:
        studies.setdefault(c["study"], c)
    draft = sum(c["status"] == "draft" for c in cards)
    t = block(t, "counts", f"**Version {version}.** {len(studies)} {'study' if len(studies) == 1 else 'studies'}, {n['mouse']} mouse sets and {n['human']} human sets. " +
              (f"{'None' if draft == len(cards) else len(cards) - draft} of the interpretations {'have' if draft != len(cards) - 1 else 'has'} been reviewed yet." if draft else "All interpretations have been reviewed."))
    t = block(t, "studies", "| Study | Measured | Sets | Source |\n|---|---|---|---|\n" + "\n".join(
        f"| `{s}` | {c['molecule']}, {c['measured_in']}: {c['topic']} | {sum(x['study'] == s and x['species'] == x['measured_in'] for x in cards)} | {c['citation'].rstrip('.')}{', PMID ' + c['pmid'] if c['pmid'] else ''} |" for s, c in studies.items()))
    t = re.sub(r"(EASY-Pickings\.(?:mouse|human)\.v)[0-9.]+(\.gmt)", lambda m: m[1] + version + m[2], t)
    put(path, t)


def main():
    dry = "--check" in sys.argv[1:]
    os.makedirs(INBOX, exist_ok=True)
    items = [f for f in sorted(os.listdir(INBOX)) if f not in SKIP and not f.startswith("._")]
    before = {c["name"]: c for c in json.load(open(os.path.join(HERE, "agent", "cards.json"), encoding="utf-8"))["sets"]}
    print(f"Found {len(items)} new stud{'y' if len(items) == 1 else 'ies'} in new_studies." if items else "Nothing new in new_studies. Rebuilding from the studies that are here.")
    with tempfile.TemporaryDirectory() as tmp:      # work on a copy, so that a problem changes nothing
        root = os.path.join(tmp, "db")
        shutil.copytree(HERE, root, ignore=shutil.ignore_patterns(".git", "new_studies", "__pycache__", ".DS_Store"))
        added = []
        for f in items:
            try:
                files = read_item(os.path.join(INBOX, f))
                S, rows = check_item(files)
                got = merge(root, S, rows, files.get("methods.txt", ""))
            except Problem as e:
                raise Problem(f"new_studies/{f}: {e}.")
            if got is None:
                print(f"  {f}: already in the library.")
            else:
                added.append((S, *got))
        path = os.path.join(root, "VERSION")
        version = open(path).read().strip()
        if added:
            a = version.split(".")
            version = ".".join(a[:-1] + [str(int(a[-1]) + 1)])
            put(path, version + "\n")
        log = run(root, "2_build.py")
        cards = {c["name"]: c for c in json.load(open(os.path.join(root, "agent", "cards.json"), encoding="utf-8"))["sets"]}
        lines = []
        for S, fresh, new in added:
            live = [s["name"] for s in fresh if s["name"] in cards]
            missing = [s["name"] for s in fresh if s["name"] not in cards and not s.get("held_back")]
            need(not missing, f"these sets have fewer than 10 genes by the library's rule: {', '.join(missing)}")
            for s in fresh:
                size = s.get("size")
                need(not size or s["name"] not in cards or cards[s["name"]]["size"] == size, f"{s['name']} has {cards.get(s['name'], {}).get('size')} genes here but {size} in EASY-Highlite")
            lines.append(f"- {'Added' if new else 'Extended'} `{S['study']}`: {len(live)} {S['species']} set{'' if len(live) == 1 else 's'} from {S['citation'].rstrip('.')}{', PMID ' + S['pmid'] if S['pmid'] else ''}.")
        for name, c in before.items():
            need(name in cards and (cards[name]["genes"] == c["genes"] or cards[name]["version"] > c["version"]), f"{name} would change its genes. Published sets keep their genes unless you raise their version")
        if added:
            p = os.path.join(root, "CHANGELOG.md")
            t = open(p, encoding="utf-8").read()
            put(p, t.replace("# Changes\n", f"# Changes\n\n## {version}, {datetime.date.today()}\n\n" + "\n".join(lines) + "\n", 1))
        readme(root, version)
        ok = run(root, "3_check.py")
        for line in lines:
            print("  " + line[2:])
        for S, fresh, new in added:
            for s in fresh:
                c = cards.get(s["name"])
                if c:
                    print(f"    {c['id']}  {c['size']:>3} genes  {c['name']}" + ("  (meaning not written yet)" if c["means"] == "Not written yet." else ""))
                    for q in c.get("similar", [])[:2]:
                        print(f"             shares {q['shared']} genes with {q['name']}, {q['times_expected']} times more than chance")
        print(log.splitlines()[-1] + ".", ok + ".")
        if dry:
            print("This was only a check. No file was changed.")
            return
        changed = 0
        for folder, _, files in os.walk(root):
            for f in files:
                a = os.path.join(folder, f)
                rel = os.path.relpath(a, root)
                b = os.path.join(HERE, rel)
                if not os.path.exists(b) or not same(a, b):
                    os.makedirs(os.path.dirname(b), exist_ok=True)
                    shutil.copyfile(a, b)
                    changed += 1
        for d in ("mouse", "human", "exports"):      # cards that no longer exist
            for folder, _, files in os.walk(os.path.join(HERE, d)):
                for f in files:
                    b = os.path.join(folder, f)
                    if f != ".DS_Store" and not os.path.exists(os.path.join(root, os.path.relpath(b, HERE))):
                        try:
                            os.remove(b)
                        except OSError:
                            print("Please delete this old file:", os.path.relpath(b, HERE))
        left = []
        for f in items:                              # they now live in studies/
            p = os.path.join(INBOX, f)
            try:
                shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
            except OSError:
                left.append(f)
        print(f"Done: version {version}, {changed} files changed." if changed else "Everything was up to date.")
        if left:
            print("You can now delete these from new_studies:", ", ".join(left))
        if changed:
            print("Next: look at the changes in GitHub Desktop, then commit and push.")


if __name__ == "__main__":
    try:
        main()
    except Problem as e:
        print(f"\nNot updated. {e}\nNo file was changed.")
        sys.exit(1)
