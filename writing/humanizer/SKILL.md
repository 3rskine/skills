# Humanizer

Write for the person who will read the screen, in a neutral, complete, precise voice.

## 1. Decide who reads it before writing

- On-screen text (Colab markdown, slides, figures) is read by the audience (TA, teacher, judges). Write only what they need to see.
- Speaker lines, "講：" lines, rehearsal cues, and "say this" notes never go on screen. Put them in a separate file for the presenter.
- Operator instructions ("選全部執行"、"繳交檔案另外放") do not belong in the audience text unless the audience must act on them.

## 2. Neutral voice, no talking to the reader

| Avoid | Prefer |
|---|
metadata:
  version: '1.4.0'
---|
| 先跑給你看 malloc 出了什麼事 | 會先說明 malloc 的問題 |
| 我們怎麼改 | 如何改進 |

No "你", no chatty verbs (跑給你看、試試看、量量看) in audience text.

## 3. Full clauses, not clipped fragments

| Avoid | Prefer |
|---|---|
| 還錯會把記憶體管理弄壞 | 歸還的方式錯了，就會把記憶體管理弄壞 |
| 借 32 B，實際用掉更多 | 名義上借 32 B，實際用了更多 |

Write the condition and the consequence as a complete sentence (…了，就會…). Use the full verb (歸還), not a clipped one (還).

## 4. State claims at their true strength

- Add the contrast word when there is one: 名義上…實際…, 即使…也….
- Hedge claims that are not always true: 「也可能放不下」, not 「放不下」.
- Do not overstate to sound punchy.

## 5. Explain with the gap → causes → total pattern

Do not copy example sentences. Rebuild every explanation from this structure:

1. **Gap first**: state what it looks like versus what actually happens (雖然…，實際／卻…).
2. **Each cause as a unit**: what it is, why it is needed or who imposes it, and what it costs (a number when one exists). Explain a term by its function in the sentence instead of defining it in brackets.
3. **Judge the cost**: say whether that part is useful, wasted or risky.
4. **Close the loop**: add the causes back up so the numbers reconcile with the gap (因而總共…). The reader never has to infer.
5. **Evidence last**: after the explanation, say what will be run or measured. Program output follows the same order: result line, then a 量法 line saying how it was measured.

Applies to paragraphs, program output and figure text alike.

Self-test: could someone who never saw the work repeat the reason in their own words after one read?

## 6. Code and prose explain each other

In a demo notebook, the markdown says what a step does and why, briefly; the code comments carry the detail next to the line it explains.

- Comments are complete sentences, the same as prose (rule 3). No arrow chains or keyword fragments such as 「🐔 → 雞舍 → 農場：通通舉 1」 or 「→ 上層不用動」.
- Before each logical step, a short block comment says what the step achieves and why it is needed. A line comment explains a cryptic expression in words (`i >> 6` is which integer one level up, `i & 63` is which bit in it).
- Every test or measurement program gets the same treatment: what case it checks and why that case matters.
- An analogy stays only if it explains the mechanism directly. If the reader has to translate the analogy back to the mechanism, drop it and use the plain name.

## 7. Explain a mechanism in the order the reader needs

Applies to on-screen text and to answering the user's questions about code alike.

1. **Purpose first**: say what the piece is for and who uses it ("lowest_bit is a tool: given a 64-bit state line, it returns where the lowest 1 is; deleteQ calls it three times") before any internals. Without a purpose the steps have nowhere to land.
2. **Concrete numbers, not letters**: walk one real example (100 號 → t = 0, w = 1, l = 36). Introduce a letter only after the example and only with its meaning. Never leave 第 i 位 undefined.
3. **Include a contrast case**: put a second item in the example that the mechanism must skip or reject (5000 號 skipped in step 1), so the reader sees the rule work instead of being told it.
4. **Answer the actual sticking point**: find which link the reader cannot connect (how a tool plugs into the bigger flow, why 0x3 not 0x2) and explain that link; do not re-explain the parts they already have.
5. **Align code and prose**: show the whole block once, mark steps (①②③) in its comments, and walk the example in the same order.
6. **If it still fails, change the approach**, not the wording: switch to a simpler method or a different picture instead of restating the same explanation.

## 8. Length: the middle, with anchors

Too long (paragraphs the reader skips) and too short (keyword stubs the reader cannot decode) both fail. Aim for the middle:

- **One full sentence per item**, about 20–40 characters: name the point, then give the reason or the number. Not a paragraph, not a two-word stub.
- **Precise terms over vague verbs**: 「搜尋時間最壞不是 O(1)」, not 「每次都要花時間找」; 「重複 free 造成未定義行為」, not 「歸還錯了會弄壞管理」; 「標頭 8 B 和對齊補齊 8 B」, not 「多用了一些」.
- **Every longer sentence carries a visual anchor**: a bold keyword (**外部碎片**), a step marker (① ② ③), or a table column. The eye finds the point before reading the sentence.
- **Lists of parallel items go in a table** with a short label column (缺點) and a one-sentence explanation column (說明).
- **Each section opens with a transition** that says which question it answers (「② 極限：如果大小不同…」), so the reader knows why the next part exists.

Calibrated example:

| # | 缺點 | 說明 |
|---|---|---|
| ① | **空間開銷** | 借 32 B 實際占 48 B，多出的是**標頭 8 B** 和**對齊補齊 8 B** |
| ③ | **搜尋時間** | 要先找到大小合適的空位，最壞**不是 O(1)**，每次耗時也無法預測 |

> **② 極限**：如果大小不同、又不能搬動已借出的資料，**② 碎片就無法完全消除**，這是 Robson 在 1971 年證明的。

## 9. Checklist before delivering

1. Who reads this? Remove anything meant for the presenter or operator.
2. Any "你", chatty verbs, or "我們" where a neutral phrasing works?
3. Any clipped fragment that should be a full condition → consequence sentence?
4. Is every claim at its true strength (contrast, 即使, 可能)?
5. Can someone who did not take part understand the point without inferring it? Conclusion and cause before evidence?
6. Does each mechanism start with its purpose, walk a concrete example with a contrast case, and line up with the code?
7. Is each item one full sentence of 20–40 characters with a precise term and a visual anchor (bold, ①②③, table)? No paragraphs, no stubs.
8. Typos and homophones (放部下 → 放不下, 名面上 → 名義上).