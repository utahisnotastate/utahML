# Technical User (Power) Guide

Advanced composition: chain every subsystem without hand-holding.

## Core stack mastery

| Layer | Compose with |
|-------|----------------|
| Data | `DataManifest.from_source` → `execute_unified_multimodal_cycle(data_manifest=...)` |
| Healing | `LazarusDaemon` + `ImmunityKernel` + `LazarusField` |
| ZEO | `execute_formon_cycle` or manual stage wiring |
| Evolution | `TopologicalEvolutionPool` feeding `ParameterEvolutionManager` |
| Telemetry | `HighDensityTelemetryLogger` on every flux callback |

## GUI + backend fusion

```python
from utah import UtahFlux, UtahSingularityNexus, LocalKnowledgeBridge

nexus = UtahSingularityNexus()
bridge = LocalKnowledgeBridge(".").index()

flux = (
    UtahFlux("Power Surface", "Nexus + KB + Formon")
    .bind_nexus(nexus)
    .multiline_input("Intent", "intent")
    .button("Run Formon", lambda f: _formon(f, nexus))
    .button("Ask KB", lambda f: f.set("out", bridge.query(f.get("intent"))))
    .multiline_output("Result", "out", height=16)
    .status_bar()
)

def _formon(f, nexus):
    import numpy as np
    r = nexus.execute_formon_cycle({"intent": f.get("intent"), "data": np.ones(8)})
    f.set("out", str(r))
```

## GUI tutorials (power notes)

- **GUI-08:** Subclass `UtahFlux`, override `_build_layout` for custom grids.
- **GUI-09:** Replace list board with export to JSONL telemetry stream.
- **GUI-10:** Pipe `UtahSynthesisEngine` output to `HolographicLens.perceive` for analysis sidecar.
- **GUI-11:** Swap `LocalKnowledgeBridge` for harvester + your embedding endpoint.
- **GUI-12:** Implement custom `FluxKnowledgeBridge.query` for gRPC/GraphQL.

## Cross-reference
`docs/technical/conventional-vs-utahml.md`, `docs/reference/FILE-REFERENCE.md`, all role guides in `docs/audiences/roles/`.
