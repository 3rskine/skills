"""Build good.docx and bad.docx for the zh-TW levels example.

Usage: python build.py  (writes into this folder)
Content is fictional. good.docx follows references/page-and-figures.zh-TW.md;
bad.docx repeats the same text with common mistakes.
"""
from pathlib import Path

import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

HERE = Path(__file__).parent

# (kind, text)
CONTENT = [
    ("title", "社區用電預測競賽報告（示範）"),
    ("L1", "壹、環境"),
    ("lead", "本節說明訓練與推論所用的硬體、軟體及資料版本。所有數字皆為示範用的虛構值，只用來展示排版層級。"),
    ("L2", "一、硬體"),
    ("body", "訓練使用一張 RTX 4060（8 GB），推論可在一般筆電的 CPU 上完成。"),
    ("L2", "二、軟體"),
    ("bullet", "Python 3.10.19、PyTorch 2.5.1、LightGBM 4.3.0。"),
    ("bullet", "所有隨機種子固定為 42，重跑結果逐位元相同。"),
    ("L1", "貳、方法"),
    ("lead", "本隊把問題拆成「基準負載」與「天氣修正」兩部分，分別建模後相加。這樣做的好處是每部分都能單獨驗證。"),
    ("L2", "一、資料處理"),
    ("L3", "（一）缺值與異常值"),
    ("body", "電表讀值缺漏時，以同一戶前後各一小時的平均補上；連續缺漏超過六小時的日子整天刪除，避免補值本身成為訊號。"),
    ("L3", "（二）特徵"),
    ("L4", "1. 時間特徵"),
    ("bullet", "小時、星期、是否國定假日。"),
    ("bullet", "距離最近颱風假的天數。"),
    ("sub", "颱風假前一天的用電通常偏高，因為住戶提前準備。"),
    ("L4", "2. 天氣特徵"),
    ("bullet", "氣溫、相對濕度，以及兩者相乘得到的體感指標。"),
    ("L2", "二、模型"),
    ("body", "基準負載用 LightGBM，天氣修正用兩層全連接網路。驗證集上的平均絕對誤差為 0.82 kWh（虛構值）。"),
]

FMT = {  # kind: (num_pos, text_pos, right, size, bold, space_before)
    "L1": (0.00, 1.13, 0.0, 16, True, 12),
    "L2": (0.00, 0.85, 0.0, 12, True, 8),
    "L3": (0.85, 2.12, 0.0, 12, True, 4),
    "L4": (2.12, 2.97, 0.0, 12, True, 4),
}


def set_fonts(run, ascii_font="Times New Roman", east="標楷體", size=12, bold=False):
    run.font.name = ascii_font
    run.font.size = Pt(size)
    run.bold = bold
    rpr = run._r.get_or_add_rPr()
    fonts = rpr.find(qn("w:rFonts"))
    if fonts is None:
        fonts = rpr.makeelement(qn("w:rFonts"), {})
        rpr.insert(0, fonts)
    for k in ("ascii", "hAnsi", "cs"):
        fonts.set(qn("w:" + k), ascii_font)
    fonts.set(qn("w:eastAsia"), east)


def place(p, num_pos, text_pos, right, space):
    pf = p.paragraph_format
    pf.left_indent = Cm(text_pos)
    pf.first_line_indent = Cm(num_pos - text_pos)
    pf.right_indent = Cm(right)
    pf.space_before = Pt(space)
    pf.space_after = Pt(0)
    pf.line_spacing = 1.0


def build_good(path):
    d = docx.Document()
    sec = d.sections[0]
    sec.left_margin = sec.right_margin = Cm(2.5)
    parent = 0.0
    for kind, text in CONTENT:
        p = d.add_paragraph()
        if kind == "title":
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            set_fonts(p.add_run(text), size=20, bold=True)
            p.paragraph_format.space_after = Pt(12)
            continue
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        if kind in FMT:
            n, t, r, size, bold, sb = FMT[kind]
            parent = t
            if kind != "L1":
                p.paragraph_format.keep_with_next = True
            place(p, n, t, r, sb)
            set_fonts(p.add_run(text), size=size, bold=bold)
        elif kind == "lead":
            place(p, 0.85, 0.0, 0.0, 2)
            set_fonts(p.add_run(text))
        elif kind == "body":
            place(p, parent, parent, 0.4, 2)
            set_fonts(p.add_run(text))
        elif kind in ("bullet", "sub"):
            base = parent + (0.5 if kind == "sub" else 0.0)
            place(p, base, base + 0.5, 0.4 if kind == "bullet" else 0.8, 2)
            set_fonts(p.add_run(("•" if kind == "bullet" else "◦") + "\t" + text))
            p.paragraph_format.tab_stops.add_tab_stop(Cm(base + 0.5))
    d.save(path)


def build_bad(path):
    """Same text, common mistakes: spaces for alignment, character-unit indents,
    one font for everything, a whole sentence made a bold heading, mixed sizes."""
    d = docx.Document()
    for kind, text in CONTENT:
        p = d.add_paragraph()
        if kind == "title":
            set_fonts(p.add_run(text), size=20, bold=True)
            continue
        if kind == "L1":
            set_fonts(p.add_run(text), ascii_font="標楷體", size=14, bold=True)
        elif kind in ("L2", "L3", "L4"):
            pad = {"L2": "", "L3": "　　", "L4": "　　　　"}[kind]
            set_fonts(p.add_run(pad + text), ascii_font="標楷體", bold=kind != "L4")
        elif kind == "body":
            # whole sentence bold, as if it were a heading
            set_fonts(p.add_run(text), ascii_font="標楷體", bold=True)
        else:
            set_fonts(p.add_run(("    " if kind == "sub" else "") + ("• " if kind != "lead" else "") + text),
                      ascii_font="標楷體", size=11)
        ind = p._p.get_or_add_pPr().makeelement(qn("w:ind"), {qn("w:leftChars"): "200", qn("w:left"): "480"})
        p._p.get_or_add_pPr().append(ind)
    d.save(path)


if __name__ == "__main__":
    build_good(HERE / "good.zh-TW.docx")
    build_bad(HERE / "bad.zh-TW.docx")
    print("built good.zh-TW.docx and bad.zh-TW.docx")
