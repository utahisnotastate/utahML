# Tutorial 11: Local Knowledge Chatbot (Utah-Flux)

Offline desktop chatbot grounded in **your repository files** — no cloud required.

## Audience companions

[audiences hub](../../audiences/README.md) — **GUI-11** per role.

## Run the example

```bash
python examples/gui/local_kb_chatbot.py
```

Indexes `.py`, `.md`, `.json` under the repo and answers via `LocalKnowledgeBridge`.

## Architecture

```
User message
    → RepositoryContextHarvester.extract_relevant_context_blocks
    → AkashicResonanceMatrix.precipitate_knowledge
    → Combined response in chat panel
```

## Minimal code

```python
import os
from utah import LocalKnowledgeBridge, UtahFlux

root = os.path.abspath(".")
bridge = LocalKnowledgeBridge(workspace_root=root)
bridge.index(extensions=[".py", ".md", ".json", ".txt"])

UtahFlux.chatbot_template(
    title="Offline Project Assistant",
    knowledge_bridge=bridge,
).run()
```

## Custom local KB

```python
from utah import FluxKnowledgeBridge, UtahFlux

class DocsOnlyBridge(FluxKnowledgeBridge):
    def __init__(self, docs_dir: str):
        from utah import AkashicResonanceMatrix
        from utah.directives import RepositoryContextHarvester
        self.h = RepositoryContextHarvester(workspace_root=docs_dir)
        self.h.assimilate_local_environment([".md"])
        self.akashic = AkashicResonanceMatrix()

    def query(self, msg: str) -> str:
        blocks = self.h.extract_relevant_context_blocks(msg)
        ctx = "\n---\n".join(blocks[:5])
        return f"{self.akashic.precipitate_knowledge(msg)}\n\nSources:\n{ctx[:2000]}"

UtahFlux.chatbot_template(knowledge_bridge=DocsOnlyBridge("docs")).run()
```

## Security notes

- Indexes only paths under `workspace_root`.
- Review indexed extensions before demos on sensitive repos.
- Not a substitute for secrets scanning — don't index `.env`.

## Conventional comparison

| Conventional RAG | This tutorial |
|------------------|---------------|
| Embed + vector DB + API | Harvester + Akashic precipitation |
| Cloud embedding fees | Fully local |

## Next

[Tutorial 12: Cloud knowledge chatbot](12-cloud-knowledge-chatbot.md)
