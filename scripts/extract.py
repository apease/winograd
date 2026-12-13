"""Extract WSCollection.xml (WSC285) into data/wsc285.json."""
import json, re, sys, xml.etree.ElementTree as ET
src, dst = sys.argv[1], sys.argv[2]
raw = open(src, encoding="iso-8859-1").read()
root = ET.fromstring(raw.encode("utf-8").decode("utf-8").replace('encoding="ISO-8859-1"', ''))
def norm(s):
    s = " ".join((s or "").split())
    return (s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"')
             .replace("\u201d", '"').replace("\u2014", "-").replace("\u2013", "-")
             .replace("\u00c2", "").replace("\u00a0", " "))
out = []
for i, sc in enumerate(root.findall("schema"), 1):
    t = sc.find("text")
    t1, pron, t2 = (norm(t.find(x).text) for x in ("txt1", "pron", "txt2"))
    ans = [norm(a.text) for a in sc.find("answers").findall("answer")]
    ca = norm(sc.find("correctAnswer").text).strip(". ")[:1]
    out.append(dict(id=i, sentence=f"{t1} {pron} {t2}".strip(), pronoun=pron,
                    candidates=ans, correct=ca, answer=ans["AB".index(ca)]))
json.dump(out, open(dst, "w"), indent=1, ensure_ascii=True)
print(len(out))
