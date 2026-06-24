# Front-End Developer Guide

Utah-Flux, OmniGlass, and UI composition for developers who own the surface layer.

## Stack reality

| Layer | utahML component | Notes |
|-------|------------------|-------|
| Desktop flux | `UtahFlux` | tkinter widgets today; intent metadata for future web projection |
| Hologram stub | `OmniGlass` | `use_flux=True` spawns flux in thread |
| Project compiler | `UtahNotebook.export_reality()` | Emits flux scaffold Python |

## Widget API (`UtahFlux`)

```python
flux = UtahFlux("Title", intent="subtitle")
flux.text_input("Label", "key")
flux.multiline_input("Label", "key", height=4)
flux.multiline_output("Label", "key", height=12)
flux.dropdown("Label", "key", ["a", "b"])
flux.button("Label", lambda f: f.set("key", "value"))
flux.image_panel("Preview", "key", width=320, height=320)
flux.status_bar("status")
flux.get("key") / flux.set("key", value)
flux.run()
```

## GUI tutorials

### GUI-08
Hello flux — pattern for button → state update → output panel.

### GUI-09
Form layout: inputs top, board output scrollable, status footer. Extend with `ttk.Treeview` in your fork.

### GUI-10
Image panel uses Pillow when installed; canvas fallback message otherwise. Bind your own `on_click` for batch grid.

### GUI-11–12
Chat transcript pattern: append-only multiline output, clear message input on send.

## OmniGlass → Flux bridge

```python
from utah import OmniGlass, UtahFlux

OmniGlass.expose(
    "strategy text",
    intent_description="Bloomberg terminal",
    use_flux=True,
    flux_builder=lambda: UtahFlux("Terminal", "Live strategy"),
)
```

## Conventions
Match tkinter `ttk` theming in corporate forks; keep business logic out of callbacks — call nexus/bridge in handlers.

## Reference
`utah/ui.py`, `docs/reference/FILE-REFERENCE.md` § ui.py.
