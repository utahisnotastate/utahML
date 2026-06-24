# Developer Guide — All Tutorials & Recipes

Full-code lens for software engineers integrating utahML.

## Core tutorials

### Core-01 — First `; wishes` mutation
Add `; wishes: <intent>` under a function; run `LazarusCodeSynthesizer.process_source_file` or save with watcher enabled. AST gate must pass before write.

### Core-02 — Watch mode
`LazarusWishFileWatcher(watch_paths, bridge, harvester).start(blocking=True)` — processes on save.

### Core-03 — Context grounding
`RepositoryContextHarvester(workspace_root).assimilate_local_environment()` seeds mutation prompts.

### Core-04 — Nexus directives
`UtahSingularityNexus().execute_unified_multimodal_cycle({"intent": "...", "data": arr})` routes via `IntentDirectiveResolver`.

### Core-05 — Immunity + deploy
`ImmunityKernel` for targeted healing; `HardwareBridge.deploy` or `python -m utah.forge --deploy`.

### Core-06 — ZEO patterns
Compose `ChronoBuffer`, `HiveMind`, `AkashicResonanceMatrix`, `UtahCore` individually.

### Core-07 — Formon cycle
`nexus.execute_formon_cycle({"intent": "...", "data": ndarray}, manifold_dimension=256, swarm_nodes=4)`.

## GUI tutorials (Utah-Flux)

### GUI-08 — Utah-Flux intro
`UtahFlux(title, intent).button(...).run()` — tkinter backend, no extra GUI deps. See `examples/gui/utah_flux_hello.py`.

### GUI-09 — Project manager app
`UtahFlux.project_manager_template()` binds nexus, logs telemetry on task add, assigns engines from intent text.

### GUI-10 — Image generator
`UtahFlux.image_generator_template(latent_dim=128)` wraps `UtahSynthesisEngine`; optional `pip install pillow` for preview.

### GUI-11 — Local KB chatbot
`LocalKnowledgeBridge(workspace_root).index()` + `UtahFlux.chatbot_template(knowledge_bridge=bridge)`.

### GUI-12 — Cloud KB chatbot
`CloudKnowledgeBridge(endpoint_url, api_key=os.environ["UTAH_CLOUD_KB_API_KEY"])` POSTs to `/query`; Akashic fallback offline.

## Recipes
See `docs/recipes/` — immortal scraper, hedge fund swarm, holographic scribe, flux chatbot compiler.

## Reference
`docs/reference/FILE-REFERENCE.md` — every symbol.
