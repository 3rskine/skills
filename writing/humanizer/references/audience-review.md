# Audience review (required before delivery)

The writer cannot judge this alone: text it wrote always feels clear to it. Send the text to a different, smaller model.

**Reviewer:** Claude Haiku 5.5 (`Agent` tool, `model: "haiku"`, a fresh agent each round, never a fork). Alternative when the user asks for it: Codex Luna 6 at medium effort (`codex exec`).

**Give it:** the full text in the order the audience meets it, the situation (what it is, who presents it, who watches), and one line per screen on what the picture or animation shows. If spoken narration exists, include it, marked as spoken.

**Do not give it:** the source report, the conversation, what the author meant, or which parts are suspected to be unclear.

## Prompt

```text
情境：{這是什麼、在哪裡發表、誰在講、誰在聽}

請你扮演台下的一名觀眾。你是這群人裡面最沒有背景知識、最容易聽不懂，但也最好奇、問題最多的人。你沒有參與製作，也沒看過報告。不懂的詞不要用專業知識替作者補完，也不要客氣。

以下是觀眾會依序看到的全部內容：
{全文，每一頁附一句畫面說明}

請依序回答：
1. 每一頁用你自己的話講一次「這頁在說什麼」。
2. 列出所有讓你停下來、看不懂或可能想成別的意思的地方：引用原句，寫出你第一個想到的意思，以及你想問的問題。一句話單獨看不懂也要列。
3. 列出讀起來不像一般人會說的詞或句子，並說明哪裡怪。
4. 看完之後，用三句話告訴沒來的朋友這份內容在講什麼。
5. 選出最看不懂的三個地方，由最嚴重排到最輕。
```

## Judge the answers

1. Compare each retelling with the intended meaning. **A wrong retelling is a defect in the text, even when the reviewer did not complain.** Fix these first.
2. For each question, decide: fix the text / the next screen or the narration already answers it / outside the scope of this text. Record the last two with a reason; do not silently drop them.
   Questions that belong to the presenter (安全嗎？哪個單位？總共多少錢？) go into a prepared Q&A list for the user, not onto the screen.
3. Check every suggested wording against the source. The reviewer finds confusion; it does not decide facts.
   Wording the user wrote or corrected stays, even when the reviewer dislikes it; report the disagreement instead.
4. Fix by making the sentence more complete or more concrete. Do not answer every question by adding text to the screen.
5. Run a new agent on the revised text. Stop when all retellings are right and the three-sentence summary matches the intended message, at most three rounds. Report what is still unclear.

After the text is final, look at the real screens: longer sentences can overflow, wrap badly, or leave old terms in legends, labels and buttons. Search the finished file for every replaced word.

A model still knows more than a real novice, so a pass is not proof. Say so, and suggest one or two real people who were not involved.
