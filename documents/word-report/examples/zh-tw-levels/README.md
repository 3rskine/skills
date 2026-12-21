[English](README.md) · [繁體中文](README.zh-TW.md)

# zh-TW formal report levels and indents: good and bad samples

The same fictional content set twice, against the [typesetting rules](../../references/page-and-figures.md).

| File | Content | Check result |
|---|---|---|
| [good.zh-TW.docx](good.zh-TW.docx) ([PDF](good.zh-TW.pdf)) | Follows the rules | `check_zh_levels.py` PASS |
| [bad.zh-TW.docx](bad.zh-TW.docx) ([PDF](bad.zh-TW.pdf)) | Common mistakes | FAIL, issues listed per paragraph |

Mistakes in the bad sample:
- Full-width spaces align （一） and 1., so wrapped lines don't align with the text.
- Character-unit indents (leftChars) override the centimetre values.
- DFKai-SB for everything; Latin text and digits are not in Times New Roman.
- A whole body sentence is bold, so it reads as a heading.
- Bullets at 11 pt and chapter headings at 14 pt instead of 20/16/12.
- No space before any paragraph, so levels run together.

## Rebuild and check

```bash
python build.py
python ../../scripts/check_zh_levels.py good.zh-TW.docx
python ../../scripts/check_zh_levels.py bad.zh-TW.docx
```

The PDFs are Word exports. The checker reads paragraphs from the first 壹、 onward; tables, captions, headers and footers still need a visual check.
