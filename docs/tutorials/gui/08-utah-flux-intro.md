# Tutorial 08: Utah-Flux Introduction

Build your first **intent-driven desktop app** with `UtahFlux` (also written **Utah-Flux** in docs).

## Audience companions

| Role | Guide |
|------|-------|
| Child | [child.md](../../audiences/roles/child.md#gui-tutorials-window-apps) |
| CEO | [ceo.md](../../audiences/roles/ceo.md) |
| Professor | [professor.md](../../audiences/roles/professor.md) |
| Developer | [developer.md](../../audiences/roles/developer.md) |
| Front-end | [frontend-developer.md](../../audiences/roles/frontend-developer.md) |
| Non-technical | [non-technical.md](../../audiences/roles/non-technical.md) |
| All roles | [audiences hub](../../audiences/README.md) |

## What is Utah-Flux?

`UtahFlux` is a declarative GUI layer in `utah/ui.py`:

- **Backend:** tkinter (stdlib — no Gradio/Streamlit required)
- **Pattern:** chain widgets → bind callbacks → `run()`
- **Integrates:** nexus, synthesis engines, knowledge bridges

## Quick run

```bash
pip install -e .
python examples/gui/utah_flux_hello.py
```

## Step-by-step code

```python
from utah import UtahFlux

flux = UtahFlux(
    title="My First Flux",
    intent="Describe what this app does in one line.",
    width=720,
    height=480,
)

flux.multiline_output("Output", "output", height=8)
flux.text_input("Your name", "name")
flux.button(
    "Greet",
    lambda f: f.set("output", f"Hello, {f.get('name') or 'traveler'}!"),
)
flux.status_bar()
flux.run()
```

## Widget reference

| Method | Purpose |
|--------|---------|
| `text_input(label, key)` | Single-line entry |
| `multiline_input(label, key, height)` | Text area input |
| `multiline_output(label, key, height)` | Scrollable output |
| `dropdown(label, key, options)` | Read-only combobox |
| `button(label, on_click)` | `on_click(flux)` callback |
| `image_panel(label, key, w, h)` | Canvas preview (Pillow optional) |
| `status_bar(key)` | Footer status line |
| `section(title)` | Visual heading |
| `bind_nexus(nexus)` | Attach `UtahSingularityNexus` |

## OmniGlass and UtahNotebook

```python
from utah import OmniGlass, UtahNotebook

# Launch flux from OmniGlass
OmniGlass.expose("data", intent_description="dashboard", use_flux=True)

# Compile ingredients → flux scaffold
nb = UtahNotebook("MyApp")
nb.dump_ingredient("./backend")
nb.define_terminus("offline chatbot")
print(nb.export_reality("generated_app.py"))
```

## Next

- [Tutorial 09: Project manager app](09-project-manager-app.md)
- [FILE-REFERENCE](../../reference/FILE-REFERENCE.md) § ui.py
