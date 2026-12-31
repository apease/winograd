#!/usr/bin/env python3
"""Generate the Winograd schema tests and the problem list.

  scripts/generate.py [--kbdir DIR] [--collection wsc|wg]

Reads scripts/winograd_data.py and data/wsc285.json and writes, in the SUMO
directory (--kbdir),
  tests/WinogradSchema/WSCnnn_slug.kif.tq          one test per schema sentence
  tests/WinogradSchema/WSCnnn_slug_control.kif.tq  its consistency control
and, here, winograd_problems.md, the sentences, their answers and
formalizations.  With --collection wg it reads scripts/winogrande_data.py and
data/winogrande_sample.json instead, and writes tests/WinoGrande/WGnnn_slug.kif.tq
and its controls in the SUMO directory and winogrande/winogrande_problems.md
here.

It checks every problem against the SUMO files (KB_FILES) and the new terms of
WinogradTerms.kif:
  * every relation, function, class and attribute a problem uses must be
    defined there (problem individuals such as Joan or Trophy1 are exempt);
  * a term defined in WinogradTerms.kif must not also be defined elsewhere in SUMO;
  * an individual used as an argument gets that argument's domain class, for
    example (instance Insert1 Process) for (reasonAttribute Insert1 ...).
    SUMO's domain declarations entail these types, but Sigma-rs uses them only
    as preconditions (guards).
Problems listed in the data module's EXCLUDED table get no test or control.
Each test names the files it needs with (file F): Merge.kif and
Mid-level-ontology.kif always, the SUMO file that defines each term the problem
uses and the files that define that term's superclasses, and
WinogradTerms.kif and WinogradBackground.kif.

It exits non-zero, writing nothing, when a check fails.
"""
import argparse, json, os, re, sys, textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

COLLECTIONS = {
    "wsc": dict(prefix="WSC", name="WSC285", module="winograd_data", data="wsc285.json",
                out=".", suite="WinogradSchema", md="winograd_problems.md", title="Winograd schemas in SUMO",
                what="Each sentence of the Winograd Schema Challenge collection (WSC285) formalized",
                kind="Winograd schema"),
    "wg": dict(prefix="WG", name="the WinoGrande sample", module="winogrande_data",
               data="winogrande_sample.json", out="winogrande", suite="WinoGrande",
               md="winogrande_problems.md",
               title="WinoGrande sample in SUMO",
               what="Each sentence of the WinoGrande dev-set sample (data/winogrande_sample.json)",
               kind="WinoGrande problem"),
}
COLL = COLLECTIONS["wsc"]

KB_FILES = ["Merge.kif", "Mid-level-ontology.kif", "emotion.kif", "QoSontology.kif",
            "Objects.kif", "Food.kif", "Sports.kif", "Law.kif", "MilitaryProcesses.kif",
            "Transportation.kif", "HouseholdAppliances.kif", "FinancialOntology.kif",
            "Weather.kif", "ComputingBrands.kif", "Economy.kif", "MilitaryPersons.kif", "Dining.kif",
            "GymEquipment.kif", "Geography.kif", "Media.kif", "ArabicCulture.kif", "Cars.kif",
            "Hotel.kif", "Communications.kif", "TransnationalIssues.kif", "WMD.kif",
            "ElectricalEngineering.kif", "VirusProteinAndCellPart.kif",
            "Medicine.kif", "MedicalConditions.kif"]
LOCAL_FILES = ["WinogradTerms.kif", "WinogradBackground.kif"]
LOGICAL = {"and", "or", "not", "=>", "<=>", "exists", "forall", "equal"}
TOKEN = re.compile(r'\(|\)|"[^"]*"|[^\s()]+')


def parse(text):
    """Parse one KIF form into nested lists of strings."""
    toks = TOKEN.findall(text)
    pos = 0

    def form():
        nonlocal pos
        t = toks[pos]; pos += 1
        if t != "(":
            return t
        out = []
        while toks[pos] != ")":
            out.append(form())
        pos += 1
        return out
    f = form()
    if pos != len(toks):
        raise ValueError(f"trailing text in {text!r}")
    return f


def fmt(node, indent=0):
    """SUMO layout: each nested form but a quantifier's variable list starts a
    new line two spaces in; atoms and closing parens stay on the current line."""
    if not isinstance(node, list):
        return node
    out = "(" + (fmt(node[0], indent) if node else "")
    for i, el in enumerate(node[1:], 1):
        if isinstance(el, list) and not (i == 1 and node[0] in ("exists", "forall")):
            out += "\n" + "  " * (indent + 1) + fmt(el, indent + 1)
        elif isinstance(el, list):
            out += " " + fmt(el, indent + 1)
        else:
            out += " " + el
    return out + ")"


DECL = re.compile(r"^\((instance|subclass|subrelation|subAttribute|domain|range|domainSubclass)"
                  r" ([A-Za-z0-9_-]+) ([A-Za-z0-9_-]+)", re.M)
DOM = re.compile(r"^\(domain ([A-Za-z0-9_-]+) ([0-9]+) ([A-Za-z0-9_-]+)\)", re.M)


class KB:
    def __init__(self, kbdir):
        self.terms, self.sup, self.domain, self.file = set(), {}, {}, {}
        self.sumo_terms = set()
        for f in KB_FILES + LOCAL_FILES:
            path = os.path.join(kbdir, f)
            text = open(path, encoding="utf-8", errors="replace").read()
            for m in DECL.finditer(text):
                self.terms.add(m.group(2))
                if f not in LOCAL_FILES:
                    self.sumo_terms.add(m.group(2))
                self.file.setdefault(m.group(2), f)
                if m.group(1) == "subclass":
                    self.sup.setdefault(m.group(2), set()).add(m.group(3))
            for m in DOM.finditer(text):
                self.domain[(m.group(1), int(m.group(2)))] = m.group(3)
        local = set()
        text = open(os.path.join(kbdir, "WinogradTerms.kif"), encoding="utf-8").read()
        for m in DECL.finditer(text):
            if m.group(1) in ("instance", "subclass"):
                local.add(m.group(2))
        self.local = local

    def supers(self, c):
        seen, todo = set(), [c]
        while todo:
            for s in self.sup.get(todo.pop(), ()):
                if s not in seen:
                    seen.add(s); todo.append(s)
        return seen


def sumo_symbols(node, out):
    """Collect the symbols in SUMO positions: heads, classes, attributes and
    other constant arguments that are not problem individuals."""
    if not isinstance(node, list) or not node:
        return
    head = node[0]
    if isinstance(head, str) and head not in LOGICAL:
        out.add(head)
    if head in ("exists", "forall"):
        sumo_symbols(node[2], out)
        return
    if head == "instance" and len(node) == 3 and isinstance(node[2], str):
        out.add(node[2])
    if head == "instance" and len(node) == 3 and isinstance(node[2], list):
        out.update(a for a in node[2][1:] if isinstance(a, str))
    if head in ("attribute", "manner", "property") and isinstance(node[2], str):
        out.add(node[2])
    if head == "orientation" and isinstance(node[3], str):
        out.add(node[3])
    if head in ("reasonAttribute", "resultAttribute", "concessiveAttribute") and isinstance(node[3], str):
        out.add(node[3])
    if head in ("greaterThanByQuality", "unexpectedlyGreaterByQuality") and isinstance(node[3], str):
        out.add(node[3])
    if head in ("material", "hinders") and isinstance(node[1 if head == "material" else 2], str):
        out.add(node[1 if head == "material" else 2])
    for el in node[1:]:
        sumo_symbols(el, out)


def problem_forms(p, data):
    forms = [parse(f) for f in p["facts"] if not f.startswith(";;")]
    return forms


def check_and_type(p, kb):
    errors, extra = [], []
    forms = problem_forms(p, None)
    used = set()
    for f in forms:
        sumo_symbols(f, used)
    for s in sorted(used):
        if not s.startswith("?") and s not in kb.terms:
            errors.append(f"{COLL['prefix']}{p['n']:03d}: {s} is not a SUMO term (nor in WinogradTerms.kif)")
    known = {}
    for f in forms:
        if isinstance(f, list) and f[0] == "instance" and isinstance(f[2], str) and f[2] in kb.terms:
            known.setdefault(f[1], set()).update(kb.supers(f[2]) | {f[2]})
    for f in forms:
        if not (isinstance(f, list) and f and f[0] not in LOGICAL and f[0] != "instance"):
            continue
        for i, arg in enumerate(f[1:], 1):
            c = kb.domain.get((f[0], i))
            if c is None or not isinstance(arg, str) or arg.startswith("?") or arg in kb.terms:
                continue
            classes = known.setdefault(arg, set())
            if c not in classes:
                extra.append(f"(instance {arg} {c})")
                classes.update(kb.supers(c) | {c})
    return errors, extra, used


def needed_files(used, kb):
    files = {"Merge.kif", "Mid-level-ontology.kif"}
    for t in used:
        for c in {t} | kb.supers(t):
            f = kb.file.get(c)
            if f and f not in LOCAL_FILES:
                files.add(f)
    return [f for f in KB_FILES if f in files] + LOCAL_FILES


def wrap(text, prefix=";; "):
    return "\n".join(textwrap.wrap(text, 80 - len(prefix), initial_indent=prefix,
                                   subsequent_indent=prefix))


def pronoun_facts(p):
    a, b = p["cands"]
    x = p["pron"]
    out = [";; The pronoun refers to one of the two candidates, which are distinct.",
           f"(or (equal {x} {a}) (equal {x} {b}))", f"(not (equal {a} {b}))"]
    if p["other"]:
        out += [";; Other1 is the candidate the pronoun does not refer to.",
                f"(or (and (equal {x} {a}) (equal Other1 {b})) (and (equal {x} {b}) (equal Other1 {a})))"]
    return out


def answer_const(p, w):
    """The correct candidate's constant: the collection's answer, or the other
    candidate when the problem is relabeled (its label judged wrong)."""
    i = "AB".index(w["correct"])
    return p["cands"][1 - i if p.get("relabel") else i]


def tq_text(p, w, extra, files):
    sid = f"{COLL['prefix']}{p['n']:03d}"
    ans = answer_const(p, w)
    origin = f"WinoGrande dev qID {w['qID']}" if "qID" in w else f"WSC285 number {p['n']}"
    lines = [f";; {COLL['kind']} {sid} ({p['slug']}), {origin}.",
             wrap(f'Original sentence: "{w["sentence"]}"'),
             wrap(f"Pronoun: \"{w['pronoun']}\"; candidates: (A) {w['candidates'][0]}, "
                  f"(B) {w['candidates'][1]}; correct answer: ({w['correct']}) {w['answer']}"),
             wrap(f"Formalization: {p['pron']} stands for the pronoun, {p['cands'][0]} for "
                  f"candidate A and {p['cands'][1]} for candidate B.")]
    if p.get("relabel"):
        lines.append(wrap(f"RELABELED: the test asks for {ans}, not the collection's answer: "
                          + p["relabel"]))
    if p["rules"]:
        lines.append(wrap("Background rules (WinogradBackground.kif): " + ", ".join(p["rules"])))
    lines += [f";; Generated by scripts/generate.py of https://github.com/apease/winograd",
              f";; from scripts/{COLL['module']}.py; edit that file.",
              f"(note {sid}_{p['slug']})", "(category WinogradSchema)", "(time 60)"]
    lines += [f"(file {f})" for f in files] + [""]
    for f in p["facts"]:
        lines.append(f if f.startswith(";;") else fmt(parse(f)))
    for f in pronoun_facts(p):
        lines.append(f if f.startswith(";;") else fmt(parse(f)))
    if extra:
        lines.append(";; Types implied by relation domains (Sigma-rs reads domains only as")
        lines.append(";; preconditions, so they are stated).")
        lines += extra
    lines += ["", "(query", f"  (equal {p['pron']} {ans}))", "", "(answer yes)", ""]
    return "\n".join(lines)


def control_text(text, p, w):
    """The consistency control of a test: the same facts, asking for the wrong
    candidate.  A proof of it shows the facts and the background contradict."""
    right = answer_const(p, w)
    wrong = p["cands"][1 - p["cands"].index(right)]
    sid = f"{COLL['prefix']}{p['n']:03d}"
    text = text.replace(f"(note {sid}_{p['slug']})", f"(note {sid}_{p['slug']}_control)")
    text = text.replace(f"  (equal {p['pron']} {right}))\n\n(answer yes)",
                        f"  (equal {p['pron']} {wrong}))\n\n(answer no)")
    head = (f";; CONSISTENCY CONTROL: asks for the wrong candidate, {wrong}.  It must not be\n"
            ";; proved; a proof means the facts and the background rules contradict.\n")
    return head + text


def md_text(problems, wsc, typed, excluded):
    out = [f"# {COLL['title']}", "",
           COLL["what"],
           "so far, with its SUMO formalization.  This file is generated by",
           f"`scripts/generate.py` from `scripts/{COLL['module']}.py`; `WBnn` names a rule",
           "of SUMO's `WinogradBackground.kif`.", ""]
    for p in problems:
        w = wsc[p["n"]]
        out += [f"## {COLL['prefix']}{p['n']:03d} {p['slug']}", "", w["sentence"], "",
                f"**Pronoun:** \"{w['pronoun']}\" -- (A) {w['candidates'][0]}, (B) {w['candidates'][1]}."
                f"  **Answer:** ({w['correct']}) {w['answer']}", "", "```"]
        for f in p["facts"] + pronoun_facts(p):
            out.append(f if f.startswith(";;") else fmt(parse(f)))
        out += ["", f"(query (equal {p['pron']} {answer_const(p, w)}))", "```", ""]
        if p["rules"]:
            out += ["Uses " + ", ".join(p["rules"]) + ".", ""]
    if excluded:
        out += ["## Excluded", "",
                "These problems are not tested: their answers ascribe emotions or character",
                "traits to animals, which is anthropomorphization.", ""]
        out += [f"- {COLL['prefix']}{n:03d}: {wsc[n]['sentence']} ({why})" for n, why in sorted(excluded.items())]
        out.append("")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--kbdir", default=os.environ.get("KBDIR", os.path.expanduser("~/workspace/sumo")))
    ap.add_argument("--collection", choices=sorted(COLLECTIONS), default="wsc")
    args = ap.parse_args()
    global COLL
    COLL = COLLECTIONS[args.collection]
    data = __import__(COLL["module"])
    excluded = getattr(data, "EXCLUDED", {})
    PROBLEMS = [p for p in data.PROBLEMS if p["n"] not in excluded]
    out = os.path.join(ROOT, COLL["out"])
    pre = COLL["prefix"]
    kb = KB(args.kbdir)
    wsc = {w["id"]: w for w in json.load(open(os.path.join(ROOT, "data", COLL["data"])))}
    errors = []
    for t in sorted(kb.local & kb.sumo_terms):
        errors.append(f"WinogradTerms.kif: {t} is already a SUMO term")
    seen = set()
    typed, files = {}, {}
    for p in PROBLEMS:
        if p["n"] in seen:
            errors.append(f"{pre}{p['n']:03d}: duplicate")
        seen.add(p["n"])
        if p["n"] not in wsc:
            errors.append(f"{pre}{p['n']:03d}: not in {COLL['name']}")
            continue
        e, extra, used = check_and_type(p, kb)
        errors += e
        typed[p["n"]] = extra
        files[p["n"]] = needed_files(used, kb)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        sys.exit(1)
    tdir = os.path.join(args.kbdir, "tests", COLL["suite"])
    os.makedirs(tdir, exist_ok=True)
    mine = re.compile(rf"^{pre}[0-9]{{3}}_.*\.kif\.tq$")
    for old in os.listdir(tdir):
        if mine.match(old):
            os.remove(os.path.join(tdir, old))
    for p in PROBLEMS:
        text = tq_text(p, wsc[p["n"]], typed[p["n"]], files[p["n"]])
        base = os.path.join(tdir, f"{pre}{p['n']:03d}_{p['slug']}")
        with open(base + ".kif.tq", "w") as fh:
            fh.write(text)
        with open(base + "_control.kif.tq", "w") as fh:
            fh.write(control_text(text, p, wsc[p["n"]]))
    with open(os.path.join(out, COLL["md"]), "w") as fh:
        fh.write(md_text(PROBLEMS, wsc, typed, excluded))
    print(f"wrote {len(PROBLEMS)} tests and controls to {tdir}/ and {COLL['md']}")


if __name__ == "__main__":
    main()
