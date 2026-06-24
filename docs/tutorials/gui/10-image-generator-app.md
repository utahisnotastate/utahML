# Tutorial 10: Image Generator App (Utah-Flux)

Desktop latent image synthesis using `UtahSynthesisEngine` with live preview.

## Audience companions

[audiences hub](../../audiences/README.md) — **GUI-10** sections per role.

## Run the example

```bash
pip install pillow   # optional, better preview
python examples/gui/image_generator_app.py
```

## Template usage

```python
from utah import UtahFlux

UtahFlux.image_generator_template(latent_dim=128).run()
```

## How generation works

1. User enters **creative intent** (used as hash seed label).
2. `torch.Generator.manual_seed(hash(intent))` fixes reproducibility.
3. `UtahSynthesisEngine` forward pass → tensor `(3, 32, 32)` in `[-1, 1]`.
4. Preview drawn on flux image canvas (Pillow) or placeholder text.

## Extended generator

```python
import torch
from utah import UtahFlux, UtahSynthesisEngine

engine = UtahSynthesisEngine(latent_dim=128, base_channels=32, output_channels=3)
flux = UtahFlux("Studio", intent="Batch latent synthesis", width=800, height=560)
flux.text_input("Intent label", "label", default="nebula")
flux.dropdown("Batch size", "batch", ["1", "4", "8"])
flux.image_panel("Preview", "preview", 320, 320)
flux.multiline_output("Log", "log", height=5)
flux.status_bar()

def generate(f):
    label = f.get("label") or "default"
    batch = int(f.get("batch") or "1")
    seed = abs(hash(label)) % (2**31)
    g = torch.Generator().manual_seed(seed)
    z = torch.randn(batch, 128, generator=g)
    with torch.no_grad():
        imgs = engine(z)
    f.set("preview", imgs[0])
    f.set("log", f"seed={seed} batch={batch} shape={tuple(imgs.shape)}")
    f.set("status", "Done")

flux.button("Generate", generate)
flux.run()
```

## Conventional comparison

See `docs/technical/conventional-vs-utahml.md` §1 and §5 — training loops vs instant forward synthesis.

## Next

[Tutorial 11: Local knowledge chatbot](11-local-knowledge-chatbot.md)
