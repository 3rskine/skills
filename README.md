# Skills

我自己寫、自己在用的 agent skills，依用途分類。每個 skill 是一個資料夾，裡面有 `SKILL.md`，可以直接放進 Claude Code（`~/.claude/skills/`）或 Codex（`~/.codex/skills/`）使用。

## 分類

### documents：文件與報告

| Skill | 用途 |
|---|---|
| [word-report](documents/word-report/) | 整理 Word 報告：依讀者任務重構內容、設計圖解、比對前後稿，逐頁驗收後交付 Word 與 PDF |

## 安裝

```bash
git clone https://github.com/3rskine/skills
cp -r skills/documents/word-report ~/.claude/skills/
```

## 授權

MIT
