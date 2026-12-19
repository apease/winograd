#!/usr/bin/env python3
"""Draw a seeded sample of WinoGrande twin pairs.

  scripts/sample_winogrande.py [--pairs N] [--seed S]

Reads data/winogrande_dev.jsonl (WinoGrande 1.1 dev set, allenai/winogrande,
CC-BY) and writes data/winogrande_sample.json: N twin pairs (the two
sentences whose qIDs share a prefix and end in -1 and -2), drawn at random
in blocks of 50: block k is a sample of the pairs not yet drawn, seeded with
S + k, so enlarging N keeps the earlier pairs and their numbers.  They are
numbered WG001.. with each pair's sentences adjacent.
Each entry has id, qID, sentence (with _ for the blank), candidates, correct
("A" or "B") and answer, the same fields generate.py reads from wsc285.json.
"""
import argparse, json, os, random

BLOCK = 50
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--pairs", type=int, default=50)
    ap.add_argument("--seed", type=int, default=20261213)
    args = ap.parse_args()
    rows = [json.loads(l) for l in open(os.path.join(ROOT, "data", "winogrande_dev.jsonl"))]
    groups = {}
    for r in rows:
        prefix, _, k = r["qID"].rpartition("-")
        groups.setdefault(prefix, {})[k] = r
    pairs = sorted(p for p, g in groups.items() if set(g) == {"1", "2"})
    chosen = []
    for block in range(0, args.pairs, BLOCK):
        rest = [p for p in pairs if p not in chosen]
        k = min(BLOCK, args.pairs - block)
        chosen += random.Random(args.seed + block // BLOCK).sample(rest, k)
    out = []
    for prefix in chosen:
        for k in ("1", "2"):
            r = groups[prefix][k]
            correct = "AB"[int(r["answer"]) - 1]
            out.append({"id": len(out) + 1, "qID": r["qID"], "sentence": r["sentence"],
                        "pronoun": "_", "candidates": [r["option1"], r["option2"]],
                        "correct": correct, "answer": r["option" + r["answer"]]})
    with open(os.path.join(ROOT, "data", "winogrande_sample.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    print(f"{len(pairs)} complete pairs in dev; wrote {len(out)} sentences")


if __name__ == "__main__":
    main()
