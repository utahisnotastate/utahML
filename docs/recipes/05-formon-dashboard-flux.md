# Recipe 05: Formon Dashboard (Utah-Flux)

Desktop dashboard that runs `execute_formon_cycle` on demand.

## Audience lens

| Role | Takeaway |
|------|----------|
| **Child** | One button runs all the magic. |
| **CEO** | Single demo surface for the full AI stack story. |
| **Professor** | Orchestration lab UI. |
| **Developer** | `bind_nexus` + button callback pattern. |
| **Front-end** | Multiline manifest viewer + status bar. |
| **ML engineer** | Inspect `geometry_energy`, `assigned_engine`. |
| **Data scientist** | Pass numpy `data` payload from file loader. |
| **PM** | Sprint review demo console. |
| **DevOps** | Health-check button → formon cycle smoke test. |
| **Enterprise architect** | Gateway to backend services behind nexus. |
| **Non-technical** | "Run analysis" button with readable output. |
| **Technical user** | Log telemetry + export manifest JSON. |

## Code

```python
import numpy as np
from utah import UtahFlux, UtahSingularityNexus

nexus = UtahSingularityNexus(trace_log_path="logs/formon_dashboard.jsonl")

flux = (
    UtahFlux("Formon Dashboard", intent="Unified ZEO pipeline console", width=900, height=640)
    .bind_nexus(nexus)
    .text_input("Intent", "intent", default="stabilize multimodal inference")
    .button("Run Formon cycle", lambda f: _run(f, nexus))
    .multiline_output("Manifest", "manifest", height=18)
    .status_bar()
)

def _run(f, nexus):
    f.set("status", "Running...")
    result = nexus.execute_formon_cycle(
        {"intent": f.get("intent"), "data": np.random.rand(4, 32)},
        manifold_dimension=128,
        swarm_nodes=3,
    )
    lines = [f"{k}: {result[k]}" for k in sorted(result.keys())]
    f.set("manifest", "\n".join(lines))
    f.set("status", result.get("status", "Done"))

flux.run()
```

## Related
[Tutorial 07](../tutorials/07-formon-cycle-pipeline.md).
