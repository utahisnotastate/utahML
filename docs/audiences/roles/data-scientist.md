# Data Scientist Guide

Data ingest, manifests, telemetry, and experiment traceability.

## Data plane

```python
from utah import DataManifest
manifest = DataManifest.from_source("telemetry.csv")
vector = manifest.to_stream_vector()
```

Use in nexus cycles: `execute_unified_multimodal_cycle({"data_manifest": manifest, "intent": "..."})`.

## Core tutorials (DS focus)

| Tutorial | DS angle |
|----------|----------|
| Core-03 | Context harvest ≈ feature store of code artifacts |
| Core-04 | Intent routing for exploratory pipelines |
| Core-07 | End-to-end manifest logging for demos |

## GUI tutorials (DS focus)

- **GUI-09:** Task board as experiment tracker — log `engine` assignment per hypothesis.
- **GUI-11:** Query local `.csv`/`.json` ingested by harvester — extend extensions list.
- **GUI-10:** Treat generator output as synthetic data augmentation toy.

## Telemetry

`HighDensityTelemetryLogger` JSONL — aggregate wish mutations and flux PM events for audit.

## Comparison doc
`docs/technical/data-scientist-guide.md` + `conventional-vs-utahml.md` §2, §3.
