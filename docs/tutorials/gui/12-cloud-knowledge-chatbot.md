# Tutorial 12: Cloud Knowledge Chatbot (Utah-Flux)

Same chat UI as Tutorial 11, but queries a **remote knowledge API** with offline Akashic fallback.

## Audience companions

[audiences hub](../../audiences/README.md) — **GUI-12** per role.

## Run the example

```bash
set UTAH_CLOUD_KB_URL=https://your-api.example.com/knowledge/v1
set UTAH_CLOUD_KB_API_KEY=your-token
python examples/gui/cloud_kb_chatbot.py
```

Without a live API, the app still runs and shows the fallback path.

## Expected API contract

`CloudKnowledgeBridge` POSTs JSON to `{UTAH_CLOUD_KB_URL}/query`:

```json
{"query": "user question here"}
```

Response (any of):

```json
{"answer": "..."}
{"result": "..."}
```

Or raw JSON/string body.

## Code

```python
import os
from utah import CloudKnowledgeBridge, UtahFlux

bridge = CloudKnowledgeBridge(
    endpoint_url=os.environ.get("UTAH_CLOUD_KB_URL", "https://api.example.com/knowledge/v1"),
    api_key=os.environ.get("UTAH_CLOUD_KB_API_KEY"),
)

UtahFlux.chatbot_template(
    title="Enterprise Knowledge Assistant",
    knowledge_bridge=bridge,
).run()
```

## Mock server (local dev)

```python
# mock_kb_server.py — run in another terminal
from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(length))
        answer = f"Echo from mock KB: {body.get('query', '')}"
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps({"answer": answer}).encode())

HTTPServer(("127.0.0.1", 8765), Handler).serve_forever()
```

```bash
set UTAH_CLOUD_KB_URL=http://127.0.0.1:8765
python examples/gui/cloud_kb_chatbot.py
```

## Hybrid pattern

Use local bridge for classified data, cloud for general knowledge — swap `FluxKnowledgeBridge` implementation per session.

## UtahNotebook export

```python
from utah import UtahNotebook

nb = UtahNotebook("Cloud_Chat_Compiler")
nb.dump_ingredient("./policies.pdf")
nb.define_terminus("Cloud-hosted chatbot with offline fallback")
nb.export_reality("compiled_chatbot.py")
```

## Next

- [Recipes hub](../../recipes/README.md)
- [Conventional vs utahML](../../technical/conventional-vs-utahml.md) §3
