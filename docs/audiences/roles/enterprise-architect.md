# Enterprise Architect Guide

Topology, governance, hybrid conventional + utahML stacks.

## Reference architecture

```
[Developers] → ; wishes / UtahFlux apps
      ↓
[Lazarus layer] → AST-safe mutation
      ↓
[UtahSingularityNexus] → directives + telemetry
      ↓
[Engines] → Synthesis / Swarm / Akashic / Context store
      ↓
[Deploy] → HardwareBridge / edge bundles
```

## GUI layer in enterprise

| App pattern | Integration point |
|-------------|-------------------|
| Utah-Flux desktop | Internal tools, ops consoles |
| Local KB chatbot | Air-gapped environments |
| Cloud KB chatbot | API gateway + auth proxy |

## Core tutorials (architecture mapping)

Map Core-01–07 to your integration zones: dev experience, orchestration, advanced research.

## Governance

- Hybrid: keep Spark/Kubeflow training; use utahML for intent glue and PoC flux UIs.
- Data residency: prefer GUI-11 pattern inside VPC.
- Codegen: mandatory PR + security scan on all Lazarus output.

## Deep dives
`docs/technical/enterprise-architecture.md`, `docs/ARCHITECTURE.md`, `docs/reference/FILE-REFERENCE.md`.
