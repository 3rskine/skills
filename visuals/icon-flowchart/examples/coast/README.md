[English](README.md) · [繁體中文](README.zh-TW.md)

# What happens when a station goes offline?

A duty officer needs to find where the reading waits and whether resending it counts twice. The monitoring network and observations are fictional.

![The draft lacks conditions. The revision labels connected, offline and replay on reconnection.](revision.en.png)

| Observation | Change | Retest |
|---|---|---|
| The draft looks as if every reading takes both paths | Put Online and Offline on the outgoing edges. Add Reconnect to the queue exit | Trace the lower path. The reading stays at the station until the connection returns |
| The original merge was correct | Keep the receiver and only one final write. Put the deduplication action at the receiver | A repeated site and sequence ID is discarded before the data store |
| A reader might equate queueing with lateness | Highlight storage in orange and put the clock rule below the figure. Draw the rates separately | A 09:00 sample received at 09:02 counts as on time, even if it waited in the queue |

![Two routes enter the same receiver before a write](flow.en.png)

[Editable input](flow.en.json) · [SVG](flow.en.svg) · [PNG](flow.en.png) · [Earlier input](initial.en.json) · [Earlier SVG](initial.en.svg)

Run from the skill directory and inspect final-proof.png. Both versions have the same actors and edges.

    python scripts/render.py examples/coast/initial.en.json initial.svg --png
    python scripts/render.py examples/coast/flow.en.json final.svg --compare initial.png

## Same data, different question

How can the network receive everything but miss its service target? Match the expected and first-receipt records by site and sequence. Apply two different time tests to each reading. Both tests can be true. Each rate uses all 360 expected readings.

![300 on time is 83.3 percent. The 60 late arrivals count toward all 360 received.](metrics.en.png)

[Values and IDs](metrics.en.json) · [SVG](metrics.en.svg) · [PNG](metrics.en.png)

## Sources and design decisions

- [C4 examples](https://c4model.com/diagrams/container#example) and [notation](https://c4model.com/diagrams/notation) informed the scoped title, direction and short labels. This example depicts behavior and does not claim to implement the C4 container model.
- [Azure architecture guidance](https://learn.microsoft.com/en-us/azure/well-architected/architect-role/design-diagrams) informed the different views for transmission, measurement and review. Only draw a return if the underlying process has one.
- [AWS architecture icons](https://aws.amazon.com/architecture/icons/) illustrate product-specific notation. A neutral [Tabler family](https://tabler.io/icons) avoids implying a cloud deployment.
- [W3C complex images](https://www.w3.org/WAI/tutorials/images/complex/) informed the title, description and adjacent explanation. Add a text alternative when embedding the PNG.

Tabler sources include [antenna](https://tabler.io/icons/icon/antenna), [cloud upload](https://tabler.io/icons/icon/cloud-upload), [archive](https://tabler.io/icons/icon/archive), [server](https://tabler.io/icons/icon/server) and [database](https://tabler.io/icons/icon/database). Scale uniformly. Color and stroke widths are adjusted. Keep [the original license](../../assets/tabler/LICENSE).

For another field, take a normal and an exceptional input from that source. Trace the actual switching label and end state. If a spatial, many-to-many or time-dependent relation does not fit, use a [custom layout](../../references/advanced.md).
