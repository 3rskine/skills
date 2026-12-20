[English](community.md) · [繁體中文](community.zh-TW.md)

# Dispatch waits for both checks

![After a resident uploads a photo, image classification and address verification run together. Dispatch creates a job when both results arrive. A conflict returns to the desk.](community.en.png)

This synthetic task came from a separate trial. Open the [equal-width comparison](community-proof.en.png). One diagram chooses a transmission route based on link state. The other starts two jobs and requires both results.

| Probe | Visible evidence |
|---|---|
| The photo has been classified but the address is pending. Can dispatch proceed? | No. Both results meet at the job desk. Its label requires both |
| Did the resident upload a separate address file? | The lower input triggers a check. Nothing in the source identifies an additional resident upload |
| Where is a conflicting order returned? | Follow the bottom arrow from the dispatcher back to the desk. No retry count was specified |

The same silhouette can convey different meanings. Check each outgoing verb, the join condition and the return destination. If partial results were allowed, that would need an explicit rule.

[Original input](community.en.json) · [SVG](community.en.svg) · [Tabler](https://tabler.io/icons) · [MIT license](../assets/tabler/LICENSE)

    python scripts/render.py examples/community.en.json work.svg --compare examples/coast/flow.en.png --width 760
