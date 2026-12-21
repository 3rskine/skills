"""Check zh-TW formal report levels, indents, sizes and fonts in a DOCX.

Usage: python check_zh_levels.py report.docx [--json]
Exit code 0 when every checked paragraph passes, 1 otherwise.

Rules follow references/page-and-figures.zh-TW.md, section
「繁中正式報告的層級與縮排」. Positions are in cm, measured from the left margin:
  num = left_indent + first_line_indent (where the number starts)
  text = left_indent (where wrapped lines align)
"""
import json
import re
import sys

import docx
from docx.oxml.ns import qn

TOL = 0.06  # cm
EMU_PER_CM = 360000

# level: (pattern, num_pos, text_pos, right, size_pt, bold, space_before_pt)
LEVELS = {
    "L1": (r"^[壹貳參肆伍陸柒捌玖拾]+、", 0.00, 1.13, 0.0, 16, True, 12),
    "L2": (r"^[一二三四五六七八九十]+、", 0.00, 0.85, 0.0, 12, True, 8),
    "L3": (r"^（[一二三四五六七八九十]+）", 0.85, 2.12, 0.0, 12, True, 4),
    "L4": (r"^\d+\.", 2.12, 2.97, 0.0, 12, True, 4),
}
BULLET = re.compile(r"^[•‧・]")
SUB_BULLET = re.compile(r"^[◦○–]")
CHAR_UNIT_ATTRS = ("leftChars", "rightChars", "firstLineChars", "hangingChars", "startChars", "endChars")


def cm(v):
    return 0.0 if v is None else v / EMU_PER_CM


def pt(v):
    return None if v is None else v.pt


def run_fonts(run, para):
    """Return (ascii, eastAsia, size_pt, bold) resolved from run, then paragraph style."""
    def from_rpr(rpr):
        if rpr is None:
            return None, None
        f = rpr.find(qn("w:rFonts"))
        if f is None:
            return None, None
        return f.get(qn("w:ascii")), f.get(qn("w:eastAsia"))

    a, e = from_rpr(run._r.rPr)
    style = para.style
    while style is not None and (a is None or e is None):
        sa, se = from_rpr(style.element.rPr)
        a, e = a or sa, e or se
        style = style.base_style
    size = run.font.size
    style = para.style
    while size is None and style is not None:
        size = style.font.size
        style = style.base_style
    bold = run.bold
    style = para.style
    while bold is None and style is not None:
        bold = style.font.bold
        style = style.base_style
    return a, e, pt(size), bool(bold)


def check(path):
    d = docx.Document(path)
    issues, counts = [], {}
    parent_text = 0.0  # text position of the latest heading
    after_l1 = seen_l1 = False
    for i, p in enumerate(d.paragraphs, 1):
        t = p.text
        if not t.strip():
            continue
        pf = p.paragraph_format
        left, first, right = cm(pf.left_indent), cm(pf.first_line_indent), cm(pf.right_indent)
        num, sb = left + first, pt(pf.space_before) or 0.0
        errs = []

        ind = p._p.pPr.find(qn("w:ind")) if p._p.pPr is not None else None
        if ind is not None:
            bad = [a for a in CHAR_UNIT_ATTRS if ind.get(qn("w:" + a)) not in (None, "0")]
            if bad:
                errs.append("character-unit indent overrides cm: " + ",".join(bad))
        if re.match(r"^[ 　\t]+", t):
            errs.append("aligned with spaces")

        kind = next((k for k, v in LEVELS.items() if re.match(v[0], t)), None)
        if kind is None and not seen_l1:
            continue  # cover title and metadata before the first 壹、 are not checked
        if kind:
            seen_l1 = True
            _, n_pos, t_pos, r_pos, size, bold, space = LEVELS[kind]
            exp = dict(num=n_pos, text=t_pos, right=r_pos, size=size, bold=bold, space=space)
            parent_text, after_l1 = t_pos, kind == "L1"
        elif BULLET.match(t) or SUB_BULLET.match(t):
            kind = "bullet" if BULLET.match(t) else "sub-bullet"
            base = parent_text + (0.0 if kind == "bullet" else 0.5)
            exp = dict(num=base, text=base + 0.5, right=0.4 if kind == "bullet" else 0.8,
                       size=12, bold=False, space=2)
            after_l1 = False
        else:
            kind = "lead" if after_l1 else "body"
            if kind == "lead":
                exp = dict(num=0.85, text=0.0, right=0.0, size=12, bold=False, space=2)
            else:
                exp = dict(num=parent_text, text=parent_text, right=0.4, size=12, bold=False, space=2)
            after_l1 = False

        if abs(num - exp["num"]) > TOL:
            errs.append(f"number/first line at {num:.2f} cm, expected {exp['num']:.2f}")
        if abs(left - exp["text"]) > TOL:
            errs.append(f"text/wrap at {left:.2f} cm, expected {exp['text']:.2f}")
        if abs(right - exp["right"]) > TOL:
            errs.append(f"right indent {right:.2f} cm, expected {exp['right']:.2f}")
        if abs(sb - exp["space"]) > 1.01:
            errs.append(f"space before {sb:.0f} pt, expected {exp['space']}")
        sizes, bolds, fonts = set(), set(), set()
        for r in p.runs:
            if not r.text.strip():
                continue
            a, e, s, b = run_fonts(r, p)
            sizes.add(s)
            bolds.add(b)
            fonts.add((a, e))
        if sizes != {exp["size"]}:
            errs.append(f"size {sorted(map(str, sizes))}, expected {exp['size']} pt")
        if kind.startswith("L") and bolds != {True}:
            errs.append("heading not bold")
        if not kind.startswith("L") and True in bolds and False not in bolds:
            errs.append("whole body/bullet paragraph is bold (sentence used as heading?)")
        for a, e in fonts:
            if a != "Times New Roman":
                errs.append(f"ASCII font {a}, expected Times New Roman")
            if e not in ("標楷體", "DFKai-SB"):
                errs.append(f"East Asian font {e}, expected 標楷體")
        counts[kind] = counts.get(kind, 0) + 1
        for msg in dict.fromkeys(errs):
            issues.append({"para": i, "kind": kind, "text": t[:30], "issue": msg})
    return counts, issues


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    path = sys.argv[1]
    counts, issues = check(path)
    if "--json" in sys.argv:
        print(json.dumps({"counts": counts, "issues": issues}, ensure_ascii=False, indent=2))
    else:
        print(f"{path}: {sum(counts.values())} paragraphs checked {counts}")
        for x in issues:
            print(f"  P{x['para']} [{x['kind']}] {x['text']!r}: {x['issue']}")
        print("PASS" if not issues else f"FAIL: {len(issues)} issues")
    sys.exit(0 if not issues else 1)


if __name__ == "__main__":
    main()
