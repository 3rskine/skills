---
name: humanizer
description: Use when writing or revising Traditional Chinese text that an audience will read on screen — notebook markdown, slides, handouts, demo pages, reports — so it reads like a careful student wrote it for the reader, not like an AI talking to the user. Trigger on 說人話、看不懂、太像 AI、改寫、潤稿、開頭段落、說明文字、demo 文字、Colab 文字, or /humanizer.
metadata:
  version: '2.0.0'
---

# Humanizer

Write for the person who will read the screen, in a neutral, complete, precise voice.

**Core standard: 沒有參與過程的人，單純看文字和解說，也能大概懂在說什麼。** When another rule conflicts with this one, this one wins.

Applies to replies written to the user in Chinese as well as to finished text.

## 0. Say it first, then write it

1. **Start from the spoken answer.** For each screen or paragraph, answer 「如果同學問這是什麼，會怎麼回答？」 in one sentence. That sentence is the draft; adjust it to a neutral written tone. If the draft uses a rarer word than the spoken answer, keep the spoken word.
2. **Check the first thought.** For each key word, write down what an outsider would think of first. If it differs from the meaning, replace the word. 「求援」 made a reader think of relief supplies; the meaning was 「求救訊息」. Both words are common, so a frequency list does not catch this.
3. **Question inherited words.** A word is not acceptable just because the report, the old draft or the source used it.
4. **One thing, one name.** Do not alternate 求援／通報／求救訊息 for the same message.
5. **Keep the words that carry the relation.** Do not drop connectives (即便…也仍然、當…時、如果…就), the subject, or what a number measures. Being short is never a reason to drop grammar.
6. **Every sentence survives alone.** Take it out of its table or heading: is it still clear who does what, and when?
7. **Unpack stacked nouns** into who does what: 「訊號餘裕」 → 「訊號仍然比需要的強」.
8. **Natural is not slangy.** Do not overcorrect into slogans or childish phrasing.

Corrections made by the user (this is the target tone):

| Written | Corrected | What was missing |
|---|---|---|
| 下最大的雨，訊號還是夠強 | 即便下最大的雨，訊號也仍然穩健 | the relation between the halves |
| 如果只靠 A 村對外連線，機率是 16.9% | 如果只靠 A 村對外連線，五個村子同時失去網路的機率是 16.9% | what the probability is of |
| 網路塞車時，求救訊息先過 | 當網路塞車時，求救訊息仍有優先權 | a full clause; it read like a slogan |
| 第一天查看災情、臨時恢復通訊 | 無人機適合在災後第一天使用，可以先查看災情，並暫時恢復通訊 | the subject; the user could not understand it |

When the user asks what a word or sentence means, that is a failed test: fix it everywhere it appears and add it to this table. Wording the user wrote or corrected is final; do not change it because a reviewer or a rule prefers something else.

### Where outsiders get stuck

Found by audience reviews of a real deck. Check every draft for each pattern; the examples only illustrate it.

| Pattern | Unclear | Clear |
|---|---|---|
| A number without its scope | 4,593 美元 | 全部村子合計，使用 90 天的費用，不含衛星 |
| A comparison without its baseline | 費用較低 | 和「五個村子各裝一套衛星」相比，費用較低 |
| Two percentages that seem to be opposites but do not add up to 100% | 全部斷線 1.3%，全部連線 86.1% | add 其他情況是只有部分村子有網路 |
| A count or group whose members are never named | 五段連線都接好之後 | A–B、B–C、B–D、D–E、D–F 這五段都連上之後 |
| Something introduced once and then missing | C 村 never appears in the failure cases | B、C 村不受影響 |
| "Another design" that was never introduced | 對照架構為 16.9% | 如果只靠 A 村做對外連線，這個機率是 16.9% |
| Optional or included? | 衛星（選配）, later treated as part of the plan | 選配，費用另計；我們建議加裝，因為… |
| A sentence that can be read the opposite way | 沒有網路可以求救 | 無法用網路求救 |
| A word with a stronger everyday or political meaning | 對岸村子 | 河另一邊的村子 |
| A subject term used without saying what it is | 堰塞湖潰堤後 | 山崩的土石堵住河道，形成堰塞湖。湖水沖破土石後… |
| The same connective in every sentence | 即便…（三次） | 即便…, 就算…, 如果… |
| A goal written as an accomplished fact | 求救訊息就能先送出去 | 我們的目標是：…也能先送出去 |

### Complete does not mean crowded

Adding the missing words makes text longer, so the structure has to carry it. In a blind test, complete sentences packed into one long table read more naturally but were harder to follow than shorter, grouped text.

1. **Group first.** Say in one sentence what the thing is and who uses it. Then group the content by the reader's questions, usually: 怎麼運作 → 有什麼效果 → 費用與限制 → 目前進度. Do not put different kinds of information into one table.
   Lead with what matters most to this audience: put the main benefit in the opening sentence, before any parts or equipment (淹水前平均 35 分鐘就會通知里民, then where the 水位計 are). Use only a benefit the source states, with its baseline and whether it is measured or simulated.
2. **Order within a group**: the normal case before the exception, the rule before its error rate, the main cost before the optional cost.
3. **One sentence, one point.** When a sentence holds two numbers with different conditions, split it, or put the two in adjacent table columns (使用系統／沒有使用系統).
4. **State a shared condition once.** If several numbers share a condition (都是電腦模擬), say it in the group's opening sentence, then keep each row short.
5. **Calculate for the reader** when the source gives everything needed (30 分鐘後提醒，再過 15 分鐘開放，總共 45 分鐘).
6. **Leave out** what this audience does not need (rule 1), instead of shortening everything.
7. **Keep numbers easy to look up.** When the reader will compare or look up two or more values of the same kind (before／after, case A／case B, prices, deadlines), put them in a small table, with the baseline as its own row or column. The sentences around it say what the difference means; they do not replace the table. For a calculated number, show the arithmetic once (0.7 × 20 ＋ 0.3 × 60 ＝ 32 分鐘) so the reader can check it. A notice or story without such values needs no table.

Add only what the source supports: no added reasons, benefits or evaluations, and do not call a number 實測 unless it was measured. If the scope, baseline or members are not in the source, ask or mark it as unknown; never fill it in by guessing.

## 1. Decide who reads it before writing

- **Ask the user first** who will read this text and what that reader must do with it (grade a demo, approve a plan, run the code), unless the conversation already says so. Do not guess.
- **Write only what that reader needs for that task.** For each sentence or comment ask: would this reader miss it if it were gone? If not, cut it. A TA grading a demo needs the problem, the method, the evidence and the cost; not build tricks, compiler flags, macro mechanics or tooling notes (e.g. `-DKBITS`, `#ifndef`, why a test harness is written a certain way). Keep those for the presenter's Q&A notes.
- On-screen text (Colab markdown, slides, figures) is read by the audience (TA, teacher, judges). Write only what they need to see.
- Speaker lines, "講：" lines, rehearsal cues, and "say this" notes never go on screen. Put them in a separate file for the presenter.
- Operator instructions ("選全部執行"、"繳交檔案另外放") do not belong in the audience text unless the audience must act on them.

## 2. Neutral voice, no talking to the reader

| Avoid | Prefer |
|---|---|
| 先跑給你看 malloc 出了什麼事 | 會先說明 malloc 的問題 |
| 我們怎麼改 | 如何改進 |

No "你", no chatty verbs (跑給你看、試試看、量量看) in audience text. 「我們」 is fine when it names who made a decision (我們建議加裝衛星).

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

- **One full sentence per item**, usually about 20–40 characters (go longer when the grammar needs it): name the point, then give the reason or the number. Not a paragraph, not a two-word stub.
- **Precise terms over vague verbs** (precise means the reader pictures the right thing, not that the word is more formal or technical): 「搜尋時間最壞不是 O(1)」, not 「每次都要花時間找」; 「重複 free 造成未定義行為」, not 「歸還錯了會弄壞管理」; 「標頭 8 B 和對齊補齊 8 B」, not 「多用了一些」.
- **Every longer sentence carries a visual anchor**: a bold keyword (**外部碎片**), a step marker (① ② ③), or a table column. The eye finds the point before reading the sentence.
- **Lists of parallel items go in a table** (same kind of information in every row; otherwise split into groups) with a short label column (缺點) and a one-sentence explanation column (說明).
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
7. Is each item a full sentence with a precise term and a visual anchor (bold, ①②③, table)? No long paragraphs, no stubs. Completeness beats the 20–40 character target.
8. Typos and homophones (放部下 → 放不下, 名面上 → 名義上).
9. Section 0: is every key word the one people would say, does every number say what it measures, and does every sentence make sense alone? Go through the 「Where outsiders get stuck」 table row by row, then check that the text is grouped by the reader's questions with one point per sentence, and that comparable numbers sit in a table.
10. **Audience review done?** Follow [references/audience-review.md](references/audience-review.md) for anything an audience will see (slides, reports, demo pages). Skip it only for chat replies and one-line edits. Fix the text, not the reviewer.
