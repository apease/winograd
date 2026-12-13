"""Look up SUMO terms: scripts/term.py [-s] NAME...  (-s: case-insensitive substring search)."""
import glob, os, re, sys
KBDIR = os.environ.get("KBDIR", os.path.expanduser("~/workspace/sumo"))
sub = sys.argv[1] == "-s"
names = sys.argv[2:] if sub else sys.argv[1:]
decl = re.compile(r"\((instance|subclass|subrelation|subAttribute|domain)\s+([A-Za-z0-9_-]+)\s+([^\s()]+)")
docre = re.compile(r'\(documentation\s+([A-Za-z0-9_-]+)\s+English\w*\s+"([^"]*)"')
info = {}
for f in sorted(glob.glob(os.path.join(KBDIR, "*.kif"))):
    if os.path.basename(f) in ("WordnetFormulas.kif", "pictureList-ImageNet.kif", "pictureList.kif", "english-alt.kif", "domain-alt.kif", "WorldAirports.kif", "WorldPorts.kif", "mondial.kif", "GeochronologicTimes.kif", "naics.kif", "CountriesAndRegions.kif", "DateTime.kif", "Elements&Molecules.kif", "VirusProteinAndCellPart.kif", "Muscles.kif", "arteries.kif", "Trees.kif", "ComputingBrands.kif", "Languages.kif", "Biography.kif", "DARPA_ARC.kif", "UXExperimentalTerms.kif"):
        continue
    text = open(f, encoding="utf-8", errors="replace").read()
    for m in decl.finditer(text):
        d = info.setdefault(m.group(2), {"files": set(), "kind": [], "doc": ""})
        d["files"].add(os.path.basename(f))
        if m.group(1) != "domain":
            d["kind"].append(f"{m.group(1)} {m.group(3).split()[0].rstrip(')')}")
    for m in docre.finditer(text):
        d = info.setdefault(m.group(1), {"files": set(), "kind": [], "doc": ""})
        d["doc"] = d["doc"] or " ".join(m.group(2).split()).replace("&%", "")
for n in names:
    hits = [k for k in info if n.lower() in k.lower()] if sub else ([n] if n in info else [])
    if not hits:
        print(f"-- {n}: NOT FOUND")
    if sub:
        print(f"{n}: " + " ".join(sorted(hits)[:40]))
        continue
    for k in sorted(hits)[:25]:
        d = info[k]
        print(f"{k} [{','.join(sorted(d['files']))}] {'; '.join(sorted(set(d['kind'])))[:120]} | {d['doc'][:110]}")
