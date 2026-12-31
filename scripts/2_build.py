"""Step 2. Build the mouse and human gene set files and their cards.

Run from the repository's top folder:  python scripts/2_build.py
Needs: Python 3.9+ and scipy. Reads every studies/<name>/study.json and its results/all_comparisons.csv.
"""
import csv, json, math, os, re, shutil, statistics
from collections import OrderedDict
from scipy.stats import hypergeom

ID = "EP-{s}-{n:04d}"


def rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def gmt(path):
    out = OrderedDict()
    for line in open(path, encoding="utf-8"):
        p = line.rstrip("\n").split("\t")
        out[p[0]] = set(p[2:])
    return out


def write(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def table(path, head, body):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(body)


def overlap(genes, sets, background):
    """Over-representation against the measured genes, with Benjamini-Hochberg FDR."""
    g = set(genes) & background
    out = []
    for name, s in sets.items():
        s = s & background
        x = len(g & s)
        if s and g:
            out.append([name, x, len(s), x * len(background) / (len(g) * len(s)),
                        float(hypergeom.sf(x - 1, len(background), len(s), len(g)))])
    out.sort(key=lambda r: r[4])
    low = 1.0
    for i in range(len(out) - 1, -1, -1):
        low = min(low, out[i][4] * len(out) / (i + 1))
        out[i].append(low)
    return [dict(set=a, shared=b, of=c, times_expected=round(d, 1), P=float(f"{e:.2g}"), FDR=float(f"{q:.2g}"))
            for a, b, c, d, e, q in out]


def time_course(C, by, R):
    """How each gene moves from one time point to the next.

    UP or DN: at least R['fold'] and FDR below R['fdr'], over all genes and steps together.
    NC: the change is smaller than R['fold'].  UN: large enough, but too variable to be sure.
    """
    steps = [by[s] for s in C["steps"]]
    genes = list(steps[0])
    cut = math.log2(R["fold"])
    p = sorted(((steps[i][g]["p"], g, i) for g in genes for i in range(len(steps))), key=lambda x: x[0])
    q, low = {}, 1.0
    for k in range(len(p) - 1, -1, -1):
        low = min(low, p[k][0] * len(p) / (k + 1))
        q[p[k][1], p[k][2]] = low
    out = OrderedDict()
    for g in genes:
        call = []
        for i, s in enumerate(steps):
            x = s[g]["lfc"]
            call.append("NC" if abs(x) < cut else "UN" if q[g, i] >= R["fdr"] else "UP" if x > 0 else "DN")
        course = [by[s][g]["lfc"] for s in C["from_start"]]
        net = by[C["from_start"][-1]][g]
        state = lambda d: "NC" if abs(d["lfc"]) < cut else "UN" if d["fdr"] >= R["fdr"] else "UP" if d["lfc"] > 0 else "DN"
        rise = "UP" in call and "DN" in call[call.index("UP") + 1:]
        fall = "DN" in call and "UP" in call[call.index("DN") + 1:]
        shape = ("unclear" if "UN" in call else "mixed" if rise and fall else "rise then fall" if rise else "fall then rise" if fall
                 else "rise" if "UP" in call else "fall" if "DN" in call
                 else {"UP": "gradual rise", "DN": "gradual fall"}.get(state(net), "no change"))
        out[g] = dict(call=call, code="_".join([C["times"][0]] + [a + b for a, b in zip(C["times"][1:], call)]), shape=shape, course=course,
                      steps=[s[g]["lfc"] for s in steps], q=[q[g, i] for i in range(len(steps))],
                      state=[state(by[s][g]) for s in C["from_start"]], span=max([0] + course) - min([0] + course))
    return out


def times(x):
    return f"{x:.1f}×" if x >= 1 else f"{x:.2f}×"


def markdown(c):
    show = lambda g: f"{g['gene']} ({' → '.join(f'{x:.1f}' for x in g['course'])})" if "course" in g else f"{g['gene']} ({times(g['fold'])})"
    L = [f"# {c['name']}", "",
         f"**{c['id']} v{c['version']} | {c['species']} | {c['status']}**", ""]
    if c.get("held_back"):
        L += [f"> **Held back. Not in the gene set file.** {c['held_back']}", ""]
    if c.get("converted_from"):
        L += [f"> **Measured in mouse, converted to human gene names.** Nothing here was measured in human cells except the check under “Evidence”. Mouse original: {c['converted_from']}.", ""]
    L += ["## What it is", "",
          f"- **Kind of set:** {c['kind']}",
          f"- **Question:** {c['question']}",
          f"- **Cells:** {c['cells']}",
          f"- **Compared:** {c['compared']}",
          f"- **Measured:** {c['molecule']}, by {c['method']}",
          f"- **Pattern:** {c['direction']}" if c.get("time_pattern") else f"- **Direction:** {c['direction']}",
          f"- **Genes:** {c['size']}" + (f" (from {c['mouse_size']} mouse genes; {c['mouse_size'] - c['size']} lost in conversion)" if c.get("mouse_size") else f" of {c['passed']} that " + ("follow this course" if c.get("time_pattern") else "passed")),
          f"- **Rule:** {c['rule']}"]
    if c.get("time_pattern"):
        T = c["time_pattern"]
        L += [f"- **Typical course** (median fold change from {T['times'][0]}): " + ", ".join(f"{a} {b:.1f}×" for a, b in zip(T["times"][1:], T["typical_course"]))]
    L += ["",
          "## What it means (draft)", "", c["means"], "",
          "**What else could cause it:** " + c["other_causes"], "",
          "**What it can't tell you:** " + c["cannot_tell"], "",
          "**What would confirm it:** " + c["confirm"], "",
          "## Evidence", "",
          "**Strongest genes" + (", with fold change from the start at each time point" if c.get("time_pattern") else "") + ":** " + ", ".join(map(show, c["top_genes"])), ""]
    if c["known_genes"]:
        L += ["**Genes from the reviewed facts:** " + ", ".join(map(show, c["known_genes"])), ""]
    L += [f"**Repeat:** {c['repeat']}", ""]
    if c["themes"]:
        L += ["**Known themes (Hallmark sets, against the measured genes):**", "",
              "| Hallmark set | Shared genes | Times expected | FDR |", "|---|---|---|---|"]
        L += [f"| {t['set']} | {t['shared']} of {t['of']} | {t['times_expected']}× | {t['FDR']:.1g} |" for t in c["themes"]]
        L += [""]
    else:
        L += ["**Known themes:** no Hallmark set passed FDR 5%.", ""]
    if c["themes_all_passed"]:
        L += [f"**Themes in the full list of {c['passed']} genes that passed:** " + ", ".join(f"{t['set']} ({t['shared']} of {t['of']}, FDR {t['FDR']:.0e})" for t in c["themes_all_passed"]), ""]
    if c.get("human_check"):
        L += [f"**Independent human check:** {c['human_check_reading']}", "",
              "Compared with RNA from human CD4 T cells activated in culture (GSE17974, PMID 20620947, sets from MSigDB C7).", "",
              "| Human RNA set | Shared genes | Times expected | P |", "|---|---|---|---|"]
        L += [f"| {t['label']} | {t['shared']} of {t['of']} | {t['times_expected']}× | {t['P']:.2g} |" for t in c["human_check"]]
        L += [""]
    L += ["## How to use it", "", "Don't use this set to interpret data."] if c.get("held_back") else ["## How to use it", "",
          f"- Use the measured genes as the background: `{c['background']}` ({c['background_size']:,} genes). Using the whole genome makes results look stronger than they are.",
          "- A gene missing from this set may simply not have been measured. Check the background file first.",
          "- TMT makes fold changes look smaller than they are, so compare ranks more than sizes."]
    L += ["", "## Source", "",
          f"{c['citation']}. PMID {c['pmid']}. https://doi.org/{c['doi']}. {c['data']}.", "",
          (f"The course of every gene: `studies/{c['study']}/results/time_patterns.csv`." if c.get("time_pattern") else
           f"Every tested gene: `studies/{c['study']}/results/all_comparisons.csv`, comparison `{c['comparison']}`."), ""]
    return "\n".join(L)


def main():
    # Older numbered .gmt files stay, so that work based on them can be repeated
    for d in ("mouse/cards", "mouse/held_back", "mouse/background", "human/cards", "human/held_back", "human/background", "exports"):
        shutil.rmtree(d, ignore_errors=True)
    m2h = {r["mouse"]: r["human"] for r in rows("reference/mouse_to_human.csv")}
    hall = {"mouse": gmt("reference/hallmark_mouse.gmt"), "human": gmt("reference/hallmark_human.gmt")}
    rna = gmt("reference/human_cd4_activation_rna.gmt")
    cards, seen = [], set()

    for study in sorted(os.listdir("studies")):
        path = f"studies/{study}/study.json"
        if not os.path.exists(path):
            continue
        S = json.load(open(path, encoding="utf-8"))
        R = S["rule"]
        by = {}
        for r in rows(f"studies/{study}/results/all_comparisons.csv"):
            by.setdefault(r["comparison"], {})[r["gene"]] = dict(lfc=float(r["log2FC"]), p=float(r["P"]), fdr=float(r["FDR"]), exp=r["experiment"], acc=r["uniprot"])
        known = [g.strip() for r in rows(S["facts"]) if r["verdict"] == "Agree" for g in r["genes"].split(",")]
        cut = math.log2(R["fold"])

        TC, used = None, {}
        if S.get("time_course"):
            C = S["time_course"]
            TC = time_course(C, by, R)

        for s in S["sets"]:
            if s["number"] in seen:
                raise SystemExit(f"Set number {s['number']} is used twice")
            seen.add(s["number"])
            timed = "pattern" in s or "shape" in s
            sign = 1 if s.get("direction") == "up" else -1
            D = by[C["from_start"][-1] if timed else s["comparison"]]
            if timed:   # the genes that follow this course, largest total change first
                fits = (lambda v: v["call"] == s["pattern"]) if "pattern" in s else (lambda v: v["shape"] == s["shape"])
                passed = sorted((g for g in TC if fits(TC[g])), key=lambda g: (-TC[g]["span"], g))
            else:
                passed = sorted((g for g in D if D[g]["fdr"] < R["fdr"] and D[g]["lfc"] * sign >= cut), key=lambda g: (-D[g]["lfc"] * sign, g))
            if len(passed) < R["smallest_set"]:
                print("too small, skipped:", s["name"], len(passed))
                continue
            genes = passed[:R["largest_set"]]
            exp = next(iter(D.values()))["exp"].replace(" ", "")
            # Repeat: activation sets in experiment 2's normal cells; Raptor sets in experiment 1's activation
            if timed:
                for g in genes:
                    used[g] = ID.format(s="M", n=s["number"])
                other = by["WT_16h_vs_0h"]
                have = [g for g in genes if g in other]
                same = sum(other[g]["lfc"] * D[g]["lfc"] > 0 for g in have)
                repeat = (f"The timing has not been repeated: the paper's second experiment only has 0 h and 16 h. Of the {len(have)} genes also measured there, {same} ({100 * same / len(have):.0f}%) end up on the same side of their starting level at 16 h.")
            elif "vs_0h" in s["comparison"] and not s["comparison"].startswith("Raptor"):
                other = by["WT_16h_vs_0h"]
                have = [g for g in genes if g in other]
                ok = sum(other[g]["lfc"] * sign >= cut and other[g]["fdr"] < R["fdr"] for g in have)
                base = [g for g in D if g in other]
                chance = sum(other[g]["lfc"] * sign >= cut and other[g]["fdr"] < R["fdr"] for g in base) / len(base)
                late = "" if s["comparison"].startswith("16h") else " That experiment has only a 16 h time point, so this shows whether the change lasts."
                repeat = (f"{ok} of the {len(have)} genes also measured in the paper's second experiment passed the same rule there at 16 h ({100 * ok / len(have):.0f}%; {100 * chance:.0f}% of all shared genes did).{late} Same lab and paper, so not an independent repeat.")
            else:
                act, rest = by["16h_vs_0h"], by["RaptorKO_vs_WT_0h"]
                have = [g for g in genes if g in act]
                up = sum(act[g]["lfc"] >= cut and act[g]["fdr"] < R["fdr"] for g in have)
                early = sum(rest[g]["lfc"] * sign >= cut and rest[g]["fdr"] < R["fdr"] for g in genes)
                repeat = (f"No repeat of the knockout is included. In the separate time course, {up} of the {len(have)} genes measured there rise with normal activation. {early} of {len(genes)} already differ the same way in resting cells.")

            first, second = ("each time point", "the one before it") if timed else S["groups"][s["comparison"]]
            for sp in ("mouse", "human"):
                letter = sp[0].upper()
                if sp == "mouse":
                    gs, src = genes, {g: g for g in genes}
                    bg = set(D)
                else:
                    src = OrderedDict()
                    for g in genes:
                        if m2h.get(g):
                            src.setdefault(m2h[g], g)
                    gs = list(src)
                    bg = {m2h[g] for g in D if m2h.get(g)}
                name = s["name"] + ("_FROM_MOUSE" if sp == "human" else "")
                if len(gs) < R["smallest_set"]:
                    print("too small after conversion, skipped:", name, len(gs))
                    continue
                def item(g):
                    d = dict(gene=g, fold=round(2 ** D[src[g]]["lfc"], 3))
                    return dict(d, course=[round(2 ** x, 2) for x in TC[src[g]]["course"]]) if timed else d
                kn = [m2h[k] if sp == "human" else k for k in genes if m2h.get(k) in known]
                bgfile = f"{sp}/background/{study}_{exp}.txt"
                write(bgfile, "\n".join(sorted(bg)) + "\n")
                c = OrderedDict(
                    id=ID.format(s=letter, n=s["number"]), name=name, version=S["version"], status=S["status"], species=sp,
                    measured_in=S["species"], converted_from=ID.format(s="M", n=s["number"]) if sp == "human" else None,
                    held_back=s.get("held_back"), topic=S["topic"], kind=s["kind"], question=s["question"], cells=S["cells"],
                    compared=f"{first} with {second}", comparison=s.get("comparison", "time pattern"), molecule=S["molecule"], method=S["method"],
                    direction=s["words"] if timed else {"up": "higher", "down": "lower"}[s["direction"]] + " in " + first + " than in " + second,
                    size=len(gs), passed=len(passed), mouse_size=len(genes) if sp == "human" else None,
                    rule=(f"Each step is UP or DN at {R['fold']}-fold or more with FDR below {100 * R['fdr']:.0f}%, NC below {R['fold']}-fold. Genes with an unclear step are left out; the {R['largest_set']} largest changes are kept" if timed else
                          f"FDR below {100 * R['fdr']:.0f}% and at least {R['fold']}-fold; the {R['largest_set']} largest changes are kept"),
                    time_pattern=dict(times=C["times"], code=("_".join([C["times"][0]] + [a + b for a, b in zip(C["times"][1:], s["pattern"])]) if "pattern" in s else s["shape"]), words=s["words"],
                                      typical_course=[round(2 ** statistics.median(TC[g]["course"][i] for g in genes), 2) for i in range(len(C["times"]) - 1)]) if timed else None,
                    means=s["means"], other_causes=s["other_causes"], cannot_tell=s["cannot_tell"], confirm=s["confirm"],
                    top_genes=[item(g) for g in gs[:12]], known_genes=[item(g) for g in dict.fromkeys(kn)],
                    repeat=repeat, themes=[t for t in overlap(gs, hall[sp], bg) if t["FDR"] < 0.05][:6],
                    themes_all_passed=[t for t in overlap([x if sp == "mouse" else m2h.get(x) for x in passed], hall[sp], bg) if t["FDR"] < 0.05][:4] if len(passed) > len(genes) else [],
                    human_check=[],
                    background=bgfile, background_size=len(bg), study=study, citation=S["citation"], pmid=S["pmid"], doi=S["doi"], data=S["data"], genes=gs)
                if sp == "human" and s.get("human_check"):
                    c["human_check_reading"] = s["human_check"]["reading"]
                    for h in s["human_check"]["times"]:
                        for end, word in (("DN", "higher"), ("UP", "lower")):   # "0H_VS_xH_DN" = lower at 0 h = higher after activation
                            k = f"GSE17974_0H_VS_{h}_IN_VITRO_ACT_CD4_TCELL_{end}"
                            t = overlap(gs, {k: rna[k]}, bg)[0]
                            c["human_check"].append(dict(label=f"{word} at {h[:-1]} h than 0 h", **{x: t[x] for x in ("set", "shared", "of", "times_expected", "P")}))
                c = OrderedDict((k, v) for k, v in c.items() if v is not None)
                cards.append(c)
                write(f"{sp}/{'held_back' if c.get('held_back') else 'cards'}/{c['id']}_{name}.md", markdown(c))

        if TC:   # every measured gene, with its course and the set it went into
            T = C["times"]
            table(f"studies/{study}/results/time_patterns.csv",
                  ["gene", "uniprot", "human_gene", "pattern", "shape"] + [f"fold_{b}_vs_{T[0]}" for b in T[1:]] + [f"state_{b}_vs_{T[0]}" for b in T[1:]] +
                  [f"step_fold_{b}_vs_{a}" for a, b in zip(T, T[1:])] + [f"step_FDR_{b}_vs_{a}" for a, b in zip(T, T[1:])] + ["set"],
                  [[g, by[C["steps"][0]][g]["acc"], m2h.get(g, ""), v["code"], v["shape"]] + [round(2 ** x, 3) for x in v["course"]] + v["state"] +
                   [round(2 ** x, 3) for x in v["steps"]] + [f"{x:.2g}" for x in v["q"]] + [used.get(g, "")] for g, v in TC.items()])

    version = open("VERSION").read().strip()
    for sp in ("mouse", "human"):
        live = [c for c in cards if c["species"] == sp and not c.get("held_back")]
        write(f"{sp}/EASY-Pickings.{sp}.v{version}.gmt",
              "".join("\t".join([c["name"], f"{c['id']} v{c['version']} {c['status']}; {c['question']} PMID {c['pmid']}"] + c["genes"]) + "\n" for c in live))
    live = [c for c in cards if not c.get("held_back")]
    write("agent/cards.json", json.dumps(dict(library="EASY-Pickings", version=version, sets=live), indent=1, ensure_ascii=False) + "\n")
    table("index.csv", ["id", "name", "species", "measured_in", "topic", "kind", "direction", "genes", "molecule", "status", "in_gene_set_file", "study", "pmid"],
          [[c["id"], c["name"], c["species"], c["measured_in"], c["topic"], c["kind"], c["direction"], c["size"], c["molecule"], c["status"],
            "no" if c.get("held_back") else "yes", c["study"], c["pmid"]] for c in cards])
    # Files for R and the Shiny apps. These names never change, so an app can always point to the same place.
    for sp in ("mouse", "human"):
        mine = [c for c in live if c["species"] == sp]
        base = f"exports/EASY-Pickings.{sp}"
        os.makedirs("exports", exist_ok=True)
        shutil.copyfile(f"{sp}/EASY-Pickings.{sp}.v{version}.gmt", f"{base}.gmt")
        write(f"{base}.tsv", "term\tgene\n" + "".join(f"{c['name']}\t{g}\n" for c in mine for g in c["genes"]))
        write(f"{base}.categories_EASY.txt", "GeneSet_Database\tGeneSet_Sub_Category\tGeneSet_Name\n" +
              "".join(f"EASY-Pickings\t{c['topic']}\t{c['name']}\n" for c in mine))
        write(f"{base}.categories_PATH-SURVEYOR.txt", "GeneSet_Database\tGeneSet_Category\tGeneSet_Sub_Category\tGeneSet_Name\n" +
              "".join(f"EASY-Pickings\t{c['topic']}\t{c['kind']}\t{c['name']}\n" for c in mine))
    keys = ["name", "id", "version", "status", "species", "measured_in", "topic", "kind", "question", "means", "other_causes",
            "cannot_tell", "confirm", "repeat", "background", "pmid"]
    clean = lambda v: str(v).replace("\t", " ").replace("\n", " ").replace('"', "'")
    write("exports/EASY-Pickings.cards.tsv", "\t".join(keys) + "\n" + "".join("\t".join(clean(c[k]) for k in keys) + "\n" for c in live))
    print(len(live), "sets released;", len(cards) - len(live), "held back")


if __name__ == "__main__":
    main()
