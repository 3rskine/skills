[English](README.md) · [繁體中文](README.zh-TW.md)

# Icon Flowchart

Draw technical architecture and workflows for a document, a site or a standalone figure. Start with [one of the nine examples](guide.md) and edit its JSON. All nine and the earlier draft have matching English and Traditional Chinese JSON, SVG and PNG files. The SVG embeds icons and retains selectable text.

![The same expected readings and first receipts give an on-time rate and a receipt rate](examples/coast/metrics.en.png)

[Conditions on arrows](examples/coast/README.md) · [Parallel checks and return](examples/community.md) · [Retrieval on dark backgrounds](examples/retrieval.en.png) · [Unequal branches](examples/library.md) · [Complex layouts](references/advanced.md)

## Install and try it

Copy the complete icon-flowchart directory to `~/.codex/skills/` or `~/.claude/skills/`. Move an older `icon` installation outside that directory. Start a new session and invoke `$icon-flowchart` or `/icon-flowchart`.

    python -m pip install resvg-py pymupdf
    python scripts/render.py examples/coast/flow.en.json example.svg --compare examples/coast/flow.en.png --width 760
    python scripts/test_render.py

For SVG alone, omit the packages and the comparison option. Use `--png` for SVG and PNG only. Install Microsoft JhengHei or Noto Sans CJK TC for Chinese. The code estimates widths. Open the rendered result at its actual size. The comparison tool matches the widths of two figures. It cannot certify their meaning.

Includes 66 outline icons from [Tabler v3.34.1](https://github.com/tabler/tabler-icons/tree/v3.34.1/icons/outline), copyright 2020–2024 Paweł Kuna, MIT. Retain the [license](assets/tabler/LICENSE) when distributing a diagram that contains them. The cases use fictional data.
