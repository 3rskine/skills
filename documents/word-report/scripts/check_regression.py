"""Compare matched page_metrics exports and scan final PDF text. Findings require a human decision."""
import argparse
import hashlib
import json
import re
from pathlib import Path

import pymupdf as pdf


def compare(before, after, pairs):
    a, b = ({page["page"]: page for page in data["pages"]} for data in (before, after))
    if not pairs:
        raise ValueError("Supply page pairs by content, starting at 1")
    rows = []
    for i, j in pairs:
        if i not in a or j not in b:
            raise ValueError(f"Unknown page pair {i}, {j}")
        x, y = a[i], b[j]
        flags = sorted(set(y["review"]) - set(x["review"]))
        gap = round(y["longest_gap_mm"] - x["longest_gap_mm"], 2)
        end = round(y["bottom_free_pct"] - x["bottom_free_pct"], 2)
        if gap >= 8:
            flags.append("gap_growth")
        if end >= 5:
            flags.append("end_growth")
        if x["modal_pt"] and y["modal_pt"] and y["modal_pt"] < x["modal_pt"]:
            flags.append("smaller_type")
        if x["size_pt"] != y["size_pt"]:
            flags.append("page_size_changed")
        rows.append(dict(pair=[i, j], gap_delta_mm=gap, bottom_delta_pp=end,
                         new_checks=flags, current_checks=y["review"]))
    return dict(pages=rows, unmatched_before=sorted(set(a)-{i for i, j in pairs}),
                unmatched_after=sorted(set(b)-{j for i, j in pairs}))


def scan(texts, terms):
    hits = []
    for rule in terms:
        for phrase in rule.get("forbid", []):
            if not phrase.strip():
                raise ValueError("Empty forbidden phrase")
            pattern = re.compile(r"\s+".join(map(re.escape, phrase.split())), re.I)
            for page, text in enumerate(texts, 1):
                if pattern.search(text):
                    hits.append(dict(page=page, phrase=phrase, term=rule["term"], source=rule["source"]))
    return hits


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    for name in ("before", "after", "plan", "final_pdf"):
        cli.add_argument(name, type=Path)
    args = cli.parse_args()
    plan, final = read(args.plan), read(args.after)
    if hashlib.sha256(args.final_pdf.read_bytes()).hexdigest() != final["pdf_sha256"]:
        cli.error("Recompute page_metrics for the current final PDF")
    result = compare(read(args.before), final, plan["pairs"])
    with pdf.open(args.final_pdf) as doc:
        texts = [page.get_text(sort=True) for page in doc]
    result["no_text_pages"] = [i for i, text in enumerate(texts, 1) if not text.strip()]
    result["term_candidates"] = scan(texts, plan["terms"])
    print(json.dumps(result, indent=2, ensure_ascii=False))
