[English](README.md) · [繁體中文](README.zh-TW.md)

# 繁中正式報告的層級與縮排：範例與反例

同一份虛構內容排兩次，對照[排版規則](../../references/page-and-figures.zh-TW.md)。

| 檔案 | 內容 | 檢查結果 |
|---|---|---|
| [good.zh-TW.docx](good.zh-TW.docx)（[PDF](good.zh-TW.pdf)） | 照規則排版 | `check_zh_levels.py` PASS |
| [bad.zh-TW.docx](bad.zh-TW.docx)（[PDF](bad.zh-TW.pdf)） | 常見錯誤 | FAIL，逐段列出問題 |

反例故意犯的錯：
- 用全形空格對齊「（一）」「1.」，換行後沒有對齊文字。
- 段落帶有字元單位縮排（leftChars），蓋掉公分設定。
- 中英文都用標楷體，英數字沒有改成 Times New Roman。
- 整句內文排成粗體，像標題。
- 條列字級 11 pt，章標題 14 pt，與規定的 20／16／12 不符。
- 段前距離全部是 0，層級之間沒有區隔。

## 重建與檢查

```bash
python build.py
python ../../scripts/check_zh_levels.py good.zh-TW.docx
python ../../scripts/check_zh_levels.py bad.zh-TW.docx
```

PDF 由 Word 匯出。檢查腳本只看封面以後、從第一個「壹、」開始的段落，表格、圖說與頁首頁尾仍需目視。
