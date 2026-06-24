# utahML File Reference

Complete reference for every module and file in the `utah` package and supporting repository paths.

## Package entry

| File | Capabilities |
|------|----------------|
| `utah/__init__.py` | Public API surface, `__version__`, auto-`LazarusDaemon.ignite()` on import |

---

## `utah/core.py` — Orchestration and manifolds

| Symbol | Purpose |
|--------|---------|
| `OntologicalManifold` | Complex lattice; `precipitate_solution(intent_vector)` collapses intent to geometry |
| `UtahCore` | Wraps manifold; `execute_formon(intent_string)` |
| `UtahSingularityNexus` | Central registry; `execute_unified_multimodal_cycle`, **`execute_formon_cycle`** |
| `UtahApp` | App shell; `synthesize(component_logic, intent_data)` |
| `OracleEyeBridge` | Event-driven intent callbacks |
| `IntentEventManifold` | `register_intent`, `resolve_intent` |
| `VoxelMapDebugger` | Spatial debug helper |
| `Manifold` | Alias of `UtahSingularityNexus` |
| `hardware_optimized` | Decorator tagging functions for edge targets |
| `detect_hardware_target` | Returns `m5stack` / `esp32` / `generic` |

**CLI:** `python -m utah.core` — nexus + Formon verification demo.

---

## `utah/ui.py` — Utah-Flux, OmniGlass, UtahNotebook

| Symbol | Purpose |
|--------|---------|
| **`UtahFlux`** | Desktop GUI flux layer (tkinter). Widgets: text, multiline, dropdown, button, image panel, status |
| **`UtahFlux.project_manager_template()`** | Sprint board + nexus engine routing |
| **`UtahFlux.image_generator_template()`** | `UtahSynthesisEngine` + preview canvas |
| **`UtahFlux.chatbot_template()`** | Conversation UI + knowledge bridge |
| `FluxKnowledgeBridge` | Abstract `query(message)` |
| `LocalKnowledgeBridge` | `RepositoryContextHarvester` + `AkashicResonanceMatrix` |
| `CloudKnowledgeBridge` | HTTP `/query` with Akashic offline fallback |
| `OmniGlass` | Intent UI projection; `use_flux=True` launches `UtahFlux` |
| `UtahNotebook` | Ingredient compiler; `export_reality()` emits flux scaffold |
| `Utah_Flux` | Alias for `UtahFlux` |

**Examples:** `examples/gui/*.py`

---

## `utah/lazarus.py` — Self-healing and `; wishes`

| Symbol | Purpose |
|--------|---------|
| `LazarusDaemon` | Global excepthook; AST NameError healing; `ignite()` |
| `ImmunityKernel` | Targeted patch routing |
| `LazarusCodeSynthesizer` | Parses `; wishes:` and rewrites functions |
| `LazarusWishFileWatcher` | Save-triggered mutation (watchdog / polling) |
| `LazarusStateGuardian` | Runtime remediation wrapper |
| `LazarusField.resurrect` | Decorator retry on failure |
| `LocalInferenceStub` / `MockInferenceBridge` | Deterministic codegen bridges |

**CLI:** `python -m utah.lazarus --wishes --watch --autofix`

---

## `utah/directives.py` — Intent routing and context

| Symbol | Purpose |
|--------|---------|
| `IntentDirectiveResolver` | Maps intent text → engine blueprint |
| `RepositoryContextHarvester` | Indexes local `.py`/`.json`/`.md`; `extract_relevant_context_blocks` |
| `IntentWrapper` | Prompt armor for synthesis |
| `CognitiveDirectives` | Epistemic derivation strings |
| `Level6Armor` | System prompt base state |

---

## `utah/data.py` — Data plane

| Symbol | Purpose |
|--------|---------|
| `DataManifest` | Unified ingest; `from_source`, `to_stream_vector` |
| `StreamVector` | Payload + metadata boundary |
| `CSVDataSource` / `JSONLDataSource` / `BinarySensorDataSource` | Source adapters |
| `SemanticFluid` | Legacy teleological data wrapper |
| `ZeroPointNetwork` | Instant-cast network placeholder |

---

## `utah/forge.py` — Generation and deploy

| Symbol | Purpose |
|--------|---------|
| `UtahSynthesisEngine` | PyTorch generative module `(B,latent)→(B,3,H,W)` |
| `GenerativeBlock` | Conv building block |
| `OntologicalForge` | Intent-based model casting |
| `AkashicForge` | `precipitate_executable(intent)` → callable |
| `HardwareBridge` | Edge deploy bundle |
| `AutoMapper` | Legacy migration helper |
| `migrate_legacy_project` | Shim to `utah.migrate` |

**CLI:** `python -m utah.forge --deploy <path> --target m5stack`

---

## `utah/memory.py` — Context and acausal memory

| Symbol | Purpose |
|--------|---------|
| `SequenceContextStore` | KV ring buffer for sequences |
| `EpistemicReactor` | Axiom → derived answer |
| `ChronoBuffer` | `retroject_logic`, `get_akashic_snapshot` |

---

## `utah/akashic_matrix.py` — Knowledge precipitation

| Symbol | Purpose |
|--------|---------|
| `AkashicResonanceMatrix` | `precipitate_knowledge`, `register_future_anchor` |

---

## `utah/perception.py` — Vision

| Symbol | Purpose |
|--------|---------|
| `OmniRetina` | `observe(path_or_url)` |
| `HolographicLens` | FFT phase-conjugate perception |
| `OmniscientOverlay` | Broadcast vision to entanglement tensor |
| `NativeVisionProcessor` | HWC numpy → CHW torch |
| `GeometricFeatureExtractor` | Conv feature encoder |

---

## `utah/swarm.py` — Multi-agent

| Symbol | Purpose |
|--------|---------|
| `CognitiveSwarm` | `bind_agent`, `manifest_solution` |
| `DistributedSwarmOrchestrator` | Async broadcast + hooks |
| `HiveMind` / `HolographicAgent` | Entangled nodes |
| `EntanglementTensor` | Shared state read/write |
| `SwarmNodeCoordinate` | Node registration |

---

## `utah/acoustic.py` — Audio

| Symbol | Purpose |
|--------|---------|
| `CymaticResonator` | Audio geometry translation |
| `WaveformMatrixParser` | STFT spectral coefficients |
| `AcousticConceptEncoder` / `AuditoryConceptEncoder` | Spectral embeddings |
| `AudioSignalMatrixProcessor` | Legacy spectrogram path |

---

## `utah/stenographer.py` — Telemetry and scribe

| Symbol | Purpose |
|--------|---------|
| `HighDensityTelemetryLogger` | JSONL `log_vector_event` |
| `HolographicStenographer` | Audio + vision deictic grounding |

---

## `utah/evolution.py` — Hyperparameter evolution

| Symbol | Purpose |
|--------|---------|
| `ParameterEvolutionManager` | Mutation propose/commit |
| `HyperparameterGenome` | Gene container |
| `TopologicalEvolutionPool` | Population evolve |
| `NegentropicAutoCatalyst` | Disorder absorption |
| `Transmuter` | Legacy evolution helper |

---

## `utah/migrate.py` — Project scaffolding

| Symbol | Purpose |
|--------|---------|
| `migrate_legacy_project` | Copy `.py` into `src/utah` layout |
| `run_migrate_cli` | CLI entry |

---

## Repository paths (non-package)

| Path | Purpose |
|------|---------|
| `docs/` | Documentation hub, tutorials, audience guides |
| `examples/gui/` | Runnable Utah-Flux desktop apps |
| `setup.py` / `pyproject.toml` | Packaging |
| `requirements.txt` | Runtime dependencies |
| `CHANGELOG.md` | Version history |
| `RELEASING.md` | PyPI / GitHub release steps |
| `.cursorrules` | Cursor autfix prompt |

---

## Execution path quick pick

| Goal | Start here |
|------|------------|
| Desktop GUI | `UtahFlux` / `examples/gui/` |
| One-call ZEO pipeline | `UtahSingularityNexus.execute_formon_cycle` |
| Code healing | `LazarusWishFileWatcher` + `; wishes` |
| Local chatbot KB | `LocalKnowledgeBridge` |
| Cloud chatbot KB | `CloudKnowledgeBridge` |
| Image synthesis | `UtahSynthesisEngine` or `image_generator_template` |
| File capabilities | This document |

See also: `docs/ARCHITECTURE.md`, `docs/technical/conventional-vs-utahml.md`.
