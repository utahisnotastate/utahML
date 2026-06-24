# Tutorial 09: Project Manager App (Utah-Flux)

Desktop sprint board that routes each task intent through `UtahSingularityNexus` and logs telemetry.

## Audience companions

[audiences hub](../../audiences/README.md) — see **GUI-09** in your role guide (`docs/audiences/roles/*.md`).

## Run the example

```bash
python examples/gui/project_manager_app.py
```

## Full implementation walkthrough

```python
from utah import UtahFlux

flux = UtahFlux.project_manager_template(workspace=".")
flux.run()
```

### What happens on "Add to sprint board"

1. Reads task title, priority, description from flux fields.
2. Calls `nexus.execute_unified_multimodal_cycle({"intent": body, "data": []})`.
3. Stores task with returned `assigned_engine` (e.g. `UtahSynthesisEngine`).
4. Updates board text and `HighDensityTelemetryLogger` event `flux_pm`.

## Custom project manager

```python
from utah import UtahFlux, UtahSingularityNexus

nexus = UtahSingularityNexus(trace_log_path="logs/pm_telemetry.jsonl")

flux = (
    UtahFlux("Team Alpha Sprint", intent="Q2 delivery board")
    .bind_nexus(nexus)
    .text_input("Story ID", "story_id")
    .text_input("Title", "task_title")
    .dropdown("Priority", "priority", ["P0", "P1", "P2"])
    .multiline_input("Acceptance intent", "task_body", height=4)
    .button("Add story", lambda f: _add_story(f, nexus))
    .multiline_output("Board", "board", height=14)
    .status_bar()
)

_stories = []

def _add_story(f, nexus):
    manifest = nexus.execute_unified_multimodal_cycle({
        "intent": f.get("task_body") or f.get("task_title"),
        "data": [],
    })
    _stories.append({
        "id": f.get("story_id"),
        "title": f.get("task_title"),
        "priority": f.get("priority"),
        "engine": manifest["assigned_engine"],
    })
    lines = [f"[{s['priority']}] {s['id']}: {s['title']} → {s['engine']}" for s in _stories]
    f.set("board", "\n".join(lines))
    f.set("status", f"Routed to {manifest['assigned_engine']}")

flux.run()
```

## Conventional comparison

| Conventional | Utah-Flux PM app |
|--------------|------------------|
| Jira + separate ML routing script | Single desktop surface + nexus |
| Custom Flask admin | `UtahFlux` widgets + telemetry JSONL |

## Next

[Tutorial 10: Image generator](10-image-generator-app.md)
