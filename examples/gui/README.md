# Utah-Flux GUI Examples

Runnable desktop apps built with `UtahFlux` (tkinter backend).

| Script | Description |
|--------|-------------|
| `utah_flux_hello.py` | Minimal flux window |
| `project_manager_app.py` | Sprint board + nexus engine assignment |
| `image_generator_app.py` | `UtahSynthesisEngine` preview panel |
| `local_kb_chatbot.py` | Offline chatbot via `LocalKnowledgeBridge` |
| `cloud_kb_chatbot.py` | Cloud API chatbot via `CloudKnowledgeBridge` |

```bash
pip install -e .
python examples/gui/utah_flux_hello.py
```

Optional: `pip install pillow` for richer image previews in the image generator.

Cloud chatbot: set `UTAH_CLOUD_KB_URL` and `UTAH_CLOUD_KB_API_KEY` environment variables.
