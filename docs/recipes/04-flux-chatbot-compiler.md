# Recipe 04: Utah-Flux Chatbot Compiler

Compile mixed ingredients into a runnable local chatbot app.

## Audience lens

| Role | Takeaway |
|------|----------|
| **Child** | Throw files in a pot, get a chat window. |
| **CEO** | Fast internal tool from existing assets. |
| **Professor** | Build systems / integration assignment. |
| **Developer** | `UtahNotebook.export_reality()` → flux scaffold. |
| **Front-end** | Customize `UtahFlux.chatbot_template` widgets. |
| **ML engineer** | Plug custom `FluxKnowledgeBridge`. |
| **Data scientist** | Index CSV/JSON via harvester extensions. |
| **PM** | "Vibe coding" deliverable template. |
| **DevOps** | Ship `compiled_chatbot.py` as internal utility. |
| **Enterprise architect** | Local-only default (`LocalKnowledgeBridge`). |
| **Non-technical** | Drag files, describe goal, run app. |
| **Technical user** | Multi-bridge router by message intent. |

## Code

```python
import utah

nb = utah.UtahNotebook("Auto_App_Compiler")
nb.dump_ingredient("./src")
nb.dump_ingredient("./docs/policies.md")
nb.define_terminus(
    "Offline chatbot over project files with Utah-Flux desktop UI."
)
scaffold = nb.export_reality("compiled_chatbot.py")
print(scaffold[:500])
```

## Run compiled app

```bash
python compiled_chatbot.py
```

## Tutorial
Full walkthrough: [Tutorial 11](../tutorials/gui/11-local-knowledge-chatbot.md).
