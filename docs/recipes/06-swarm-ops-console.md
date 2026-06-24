# Recipe 06: Multi-Agent Ops Console (Utah-Flux)

Monitor `HiveMind` synchronization from a desktop console.

## Audience lens

| Role | Takeaway |
|------|----------|
| **Child** | See robot teammates update together. |
| **CEO** | Visual multi-agent ops story. |
| **Professor** | Distributed systems blackboard demo. |
| **Developer** | `HiveMind` + `EntanglementTensor.read_state`. |
| **Front-end** | Live multiline state panel. |
| **ML engineer** | Feed real anomaly tensors into `observe_and_adapt`. |
| **Data scientist** | Log swarm actions to JSONL. |
| **PM** | Incident response tabletop demo. |
| **DevOps** | Wire alerts from `swarm_actions` output. |
| **Enterprise architect** | Ops console separate from agent execution tier. |
| **Non-technical** | Control room for AI helpers. |
| **Technical user** | Async `DistributedSwarmOrchestrator` in background thread. |

## Code

```python
from utah import EntanglementTensor, HiveMind, UtahFlux

hive = HiveMind(node_count=4)

flux = UtahFlux("Swarm Ops", intent="HiveMind synchronization console")
flux.multiline_output("Swarm log", "log", height=14)
flux.text_input("Anomaly severity (0-1)", "severity", default="0.5")
flux.status_bar()

def sync(f):
    sev = float(f.get("severity") or "0.5")
    hive.nodes[0].observe_and_adapt({"anomaly": True, "severity": sev})
    actions = hive.synchronize()
    state = EntanglementTensor.read_state()
    prior = f.get("log") or ""
    f.set(
        "log",
        f"{prior}\n---\nactions={actions}\nentangled_size={len(state)}\n".strip(),
    )
    f.set("status", "Synchronized")

flux.button("Synchronize hive", sync)
flux.run()
```

## Related
[Tutorial 06](../tutorials/06-zeo-architect-patterns.md) §3.
