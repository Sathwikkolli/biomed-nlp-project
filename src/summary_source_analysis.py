"""
summary_source_analysis.py
--------------------------
Step 11 of the pipeline (Dec 12): where in the abstract does each summary's
content come from, and are any summaries cut off?

Motivation: the reference summary is the CONCLUSION, which mostly restates
the RESULTS. A summarizer that copies the BACKGROUND (as news-trained models
tend to do, because news articles put the key facts first) can reach similar
ROUGE scores while missing the trial's actual findings.

For each summary we split its word bigrams across the input sections
(BACKGROUND, OBJECTIVE, METHODS, RESULTS) according to where they occur,
and report the average share per section. We also count:
  * summaries that do not end with sentence punctuation (cut off by the
    abstractive model's maximum output length), and
  * summaries that start with the first sentence of the input (lead bias).

Outputs
  results/tables/summary_source_sections.csv / .md
  results/figures/summary_source_sections.png

Usage:
    python src/summary_source_analysis.py
"""

import re
from collections import Counter

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

import config
from utils import read_jsonl

SECTION_ORDER = ["BACKGROUND", "OBJECTIVE", "METHODS", "RESULTS", "OTHER"]
# Map the many PubMed section labels onto five coarse categories
LABEL_MAP = [
    ("BACKGROUND", "BACKGROUND"), ("INTRODUCTION", "BACKGROUND"), ("CONTEXT", "BACKGROUND"),
    ("OBJECTIVE", "OBJECTIVE"), ("AIM", "OBJECTIVE"), ("PURPOSE", "OBJECTIVE"),
    ("METHOD", "METHODS"), ("DESIGN", "METHODS"), ("PARTICIPANT", "METHODS"),
    ("PATIENT", "METHODS"), ("SETTING", "METHODS"), ("INTERVENTION", "METHODS"),
    ("RESULT", "RESULTS"), ("FINDING", "RESULTS"), ("OUTCOME", "RESULTS"),
]


def coarse(label: str) -> str:
    """Map a PubMed section label to a coarse category."""
    up = label.upper()
    for key, cat in LABEL_MAP:
        if key in up:
            return cat
    return "OTHER"


def words(s: str):
    """Return the lower-cased words of `s`."""
    return re.findall(r"[a-z0-9]+", s.lower())


def bigrams(s: str):
    """Return the word bigrams of `s`."""
    w = words(s)
    return list(zip(w, w[1:]))


def main() -> None:
    """Find which input sections each summary draws from."""
    docs = {d["pmid"]: d for d in read_jsonl(config.PUBMED_JSONL)}
    rows, per_doc = [], []
    for system, fname in config.SUMMARY_SYSTEMS.items():
        share_sum = Counter()
        cut_off = lead = 0
        summaries = read_jsonl(config.PRED_DIR / fname)
        for rec in summaries:
            d = docs[rec["pmid"]]
            sb = bigrams(rec["summary"])
            hits = Counter()
            for sec in d["input_sections"]:
                sec_bg = set(bigrams(sec["text"]))
                hits[coarse(sec["label"])] += sum(b in sec_bg for b in sb)
            total = sum(hits.values()) or 1
            shares = {c: hits[c] / total for c in SECTION_ORDER}
            share_sum.update(shares)
            is_cut = not rec["summary"].rstrip().endswith((".", "!", "?", ")"))
            is_lead = words(rec["summary"])[:8] == words(d["input_text"])[:8]
            cut_off += is_cut
            lead += is_lead
            per_doc.append({"system": system, "pmid": rec["pmid"], "cut_off": is_cut,
                            "starts_with_first_sentence": is_lead,
                            **{f"share_{c.lower()}": round(shares[c], 3) for c in SECTION_ORDER}})
        n = len(summaries)
        rows.append({"system": system,
                     **{c: round(share_sum[c] / n, 3) for c in SECTION_ORDER},
                     "cut_off_summaries": f"{cut_off}/{n}",
                     "starts_with_first_input_sentence": f"{lead}/{n}"})

    res = pd.DataFrame(rows)
    res.to_csv(config.TABLE_DIR / "summary_source_sections.csv", index=False)
    pd.DataFrame(per_doc).to_csv(config.TABLE_DIR / "summary_source_sections_per_doc.csv", index=False)
    with open(config.TABLE_DIR / "summary_source_sections.md", "w", encoding="utf-8") as f:
        f.write("# Which abstract section does the summary content come from?\n\n")
        f.write("Values = average share of summary bigrams found in each input section.\n\n")
        f.write(res.to_markdown(index=False))
        f.write("\n")
    print(res.to_string(index=False))

    # Stacked horizontal bar chart
    fig, ax = plt.subplots(figsize=(8, 2.8))
    left = [0.0] * len(res)
    for c in SECTION_ORDER[:-1]:
        vals = res[c].tolist()
        bars = ax.barh(res["system"], vals, left=left, label=c.capitalize())
        ax.bar_label(bars, labels=[f"{v:.0%}" if v >= 0.06 else "" for v in vals],
                     label_type="center", fontsize=9, color="white")
        left = [l + v for l, v in zip(left, vals)]
    ax.set_xlim(0, 1)
    ax.set_xlabel("Share of summary bigrams taken from each input section")
    ax.legend(ncol=4, frameon=False, loc="upper center", bbox_to_anchor=(0.5, 1.3))
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(config.FIG_DIR / "summary_source_sections.png", dpi=200)


if __name__ == "__main__":
    main()
