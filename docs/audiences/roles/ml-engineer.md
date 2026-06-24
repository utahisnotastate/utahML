# ML Engineer Guide

Models, synthesis engines, Formon pipelines, and evaluation discipline.

## Model-related APIs

| API | ML role |
|-----|---------|
| `UtahSynthesisEngine` | Generative forward pass — use for GUI-10 and baselines |
| `OntologicalForge.cast_model` | Intent-conditioned architecture placeholder |
| `GeometricFeatureExtractor` | Vision encoder blocks |
| `WaveformMatrixParser` | Spectral front-end |
| `execute_formon_cycle` | Orchestration integration test harness |

## Core tutorials (ML focus)

- **Core-04/07:** Intent → engine routing; log `assigned_engine` and `geometry_energy`.
- **Core-06:** `ChronoBuffer.retroject_logic` as state alignment preprocessor.

## GUI tutorials (ML focus)

### GUI-10 — Image generator
- Latent dim, seed from intent hash — document reproducibility.
- Extend: batch size slider, save PNG via Pillow.

### GUI-11 — Local KB
- Not a replacement for fine-tuned RAG; use harvester chunks as prompt context.
- Benchmark against your embedding index on recall@k.

### GUI-12 — Cloud KB
- Treat as inference endpoint; log latency and fallback rate to Akashic.

## Training loops
utahML does not remove training for SOTA tasks — use conventional loops alongside `DataManifest` ingest. See `docs/technical/conventional-vs-utahml.md` §1.

## Recipes
Recipe 2 (hedge fund) — swarm + forge composition pattern.
