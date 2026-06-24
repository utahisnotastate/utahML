# DevOps / SRE Guide

Deploy, watch mode in CI, telemetry, and environment variables.

## CLIs and entry points

```bash
python -m utah.forge --deploy ./app --target m5stack --output-dir ./bundle
python -m utah.lazarus --watch . --wishes
python -m utah.migrate --source ./legacy --target ./scaffold
```

## Environment variables

| Variable | Used by |
|----------|---------|
| `UTAH_CLOUD_KB_URL` | `CloudKnowledgeBridge` (GUI-12) |
| `UTAH_CLOUD_KB_API_KEY` | Bearer token for cloud KB |

## Core tutorials (ops focus)

- **Core-02:** Run watcher in dev containers only; never on prod writers.
- **Core-05:** `HardwareBridge` artifact layout for edge CI.
- **Core-07:** Smoke test `execute_formon_cycle` in deployment health checks.

## GUI tutorials (ops focus)

- Package `examples/gui/*.py` with `pip install utahml` in internal PyPI.
- Headless CI: import `UtahFlux` templates without `run()` — call underlying handlers.
- Log ship: tail nexus `trace_log_path` JSONL.

## Telemetry alerts

Parse `HighDensityTelemetryLogger` for `flux_pm`, `formon_cycle`, `nexus_core` domains.

## Reference
`docs/technical/enterprise-architecture.md` deployment tiers.
