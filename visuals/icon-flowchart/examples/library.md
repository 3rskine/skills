[English](library.md) · [繁體中文](library.zh-TW.md)

# A short branch and a waiting list

A reader requests a hold. If a book is available the library reserves it. Otherwise the reader joins the queue and waits for a return. Both paths notify the reader only after a copy is reserved. No pickup deadline, cancellation rule or notification channel was supplied.

![A hold with two possible paths and one pickup notice](library.en.png)

See the [original Chinese side-by-side revision](library-comparison.png). The first independent submission preserved both routes and the return condition but did not supply visual proof. The rendering command now generates a comparison directly. This was one exercise.

| Reading problem | Change | Test |
|---|---|---|
| A bare yes or no is ambiguous | Move the complete condition to the start of each path and combine the request with the inventory lookup | Either branch tells a newcomer what is being checked |
| Paths have different lengths | A long return line leaves room for joining, waiting and reserving on the right | The direct route skips the queue. Both reserve before notifying |
| Color can obscure role differences | Use a [shelf](https://tabler.io/icons/icon/books), [bookmark](https://tabler.io/icons/icon/bookmark), [list](https://tabler.io/icons/icon/list-numbers), [book](https://tabler.io/icons/icon/book) and [bell](https://tabler.io/icons/icon/bell) | Identify each object by silhouette before reading the action. See the [license](../assets/tabler/LICENSE) |

[Preview](library.en.png) · [Vector](library.en.svg) · [JSON](library.en.json)

    python scripts/render.py INPUT.json output.svg --compare examples/library.en.png --width 560

The `decision` layout supports one entry, two exclusive choices of one to four steps each and a shared finish. Entry and finish use `[icon, action, detail]`. A choice includes `when` and `steps`. Each step is `[icon, action]`. For concurrent work, distinct destinations, nesting or feedback, use a horizontal layout or [manual partitioning](../references/advanced.md). Check narrow screens at the actual width.
