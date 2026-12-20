# Skills

我自己寫、自己在用的 agent skills，依用途分類。每個 skill 是一個資料夾，裡面有 `SKILL.md`，可以直接放進 Claude Code（`~/.claude/skills/`）或 Codex（`~/.codex/skills/`）使用。

## 分類

### documents：文件與報告

| Skill | 用途 |
|---|---|
| [word-report](documents/word-report/) | 整理 Word 報告：依讀者任務重構內容、設計圖解、比對前後稿，逐頁驗收後交付 Word 與 PDF |

### presentations：簡報與敘事設計

| Skill | 用途 |
|---|---|
| [ppt-storytelling-pro](presentations/ppt-storytelling-pro/) | 以觀眾理解與決策為核心，規劃論點、證據、機制、視覺敘事與多深度 PowerPoint 播放路徑，並驗證實際交付物（v1.0.0） |

### visuals｜獨立圖解

| Skill | 用途 |
|---|---|
| [icon](visuals/icon/) | 畫系統架構、資料流、分支與審查回路。內建 62 個 Tabler 圖示與四組可執行範例，輸出 SVG 或 PNG。 |

## 安裝

```bash
git clone https://github.com/3rskine/skills
mkdir -p ~/.codex/skills ~/.claude/skills
cp -r skills/visuals/icon ~/.codex/skills/
cp -r skills/visuals/icon ~/.claude/skills/
cp -r skills/documents/word-report ~/.claude/skills/
cp -r skills/presentations/ppt-storytelling-pro ~/.claude/skills/
```

## 授權

MIT
