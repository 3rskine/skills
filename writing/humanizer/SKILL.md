# Humanizer

Write for the person who will read the screen, in a neutral, complete, precise voice.

## 1. Decide who reads it before writing

- On-screen text (Colab markdown, slides, figures) is read by the audience (TA, teacher, judges). Write only what they need to see.
- Speaker lines, "講：" lines, rehearsal cues, and "say this" notes never go on screen. Put them in a separate file for the presenter.
- Operator instructions ("選全部執行"、"繳交檔案另外放") do not belong in the audience text unless the audience must act on them.

## 2. Neutral voice, no talking to the reader

| Avoid | Prefer |
|---|---|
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

## 5. Checklist before delivering

1. Who reads this? Remove anything meant for the presenter or operator.
2. Any "你", chatty verbs, or "我們" where a neutral phrasing works?
3. Any clipped fragment that should be a full condition → consequence sentence?
4. Is every claim at its true strength (contrast, 即使, 可能)?
5. Typos and homophones (放部下 → 放不下, 名面上 → 名義上).
E
ls ~/.claude/skills/humanizer