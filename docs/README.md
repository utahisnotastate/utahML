# utahML Documentation Hub

This hub organizes guides, tutorials, recipes, and **role-specific companions** so every reader starts at the right depth.

## Start here

| Resource | Description |
|----------|-------------|
| [Audience hub](audiences/README.md) | **12 role guides** (child, CEO, professor, developer, front-end, ML engineer, …) |
| [FILE-REFERENCE](reference/FILE-REFERENCE.md) | **Every module and file** — capabilities and symbols |
| [ARCHITECTURE](ARCHITECTURE.md) | Module map + orchestration paths |
| [Conventional vs utahML](technical/conventional-vs-utahml.md) | Side-by-side code comparisons |
| [Recipes](recipes/README.md) | Enhanced cookbooks with audience lenses |
| [GUI examples](../examples/gui/README.md) | Runnable Utah-Flux desktop apps |

## Choose your role

| Role | Guide |
|------|-------|
| Child / beginner | [audiences/roles/child.md](audiences/roles/child.md) |
| Non-technical | [audiences/roles/non-technical.md](audiences/roles/non-technical.md) |
| CEO / executive | [audiences/roles/ceo.md](audiences/roles/ceo.md) |
| Professor | [audiences/roles/professor.md](audiences/roles/professor.md) |
| Developer | [audiences/roles/developer.md](audiences/roles/developer.md) |
| Front-end developer | [audiences/roles/frontend-developer.md](audiences/roles/frontend-developer.md) |
| ML engineer | [audiences/roles/ml-engineer.md](audiences/roles/ml-engineer.md) |
| Data scientist | [audiences/roles/data-scientist.md](audiences/roles/data-scientist.md) + [technical/data-scientist-guide.md](technical/data-scientist-guide.md) |
| Product manager | [audiences/roles/product-manager.md](audiences/roles/product-manager.md) + [non-technical/project-manager-overview.md](non-technical/project-manager-overview.md) |
| DevOps / SRE | [audiences/roles/devops-engineer.md](audiences/roles/devops-engineer.md) |
| Enterprise architect | [audiences/roles/enterprise-architect.md](audiences/roles/enterprise-architect.md) + [technical/enterprise-architecture.md](technical/enterprise-architecture.md) |
| Technical power user | [audiences/roles/technical-user.md](audiences/roles/technical-user.md) |

## Core tutorial track (01–07)

Each tutorial has role-specific notes in `docs/audiences/roles/*.md` (sections **Core-01** … **Core-07**).

| # | Tutorial |
|---|----------|
| 01 | [First `; wishes` mutation](tutorials/01-first-wish-mutation.md) |
| 02 | [Watch mode](tutorials/02-watch-mode.md) |
| 03 | [Context-grounded mutation](tutorials/03-context-grounded-mutation.md) |
| 04 | [Nexus directives](tutorials/04-nexus-directives-walkthrough.md) |
| 05 | [Immunity + deploy](tutorials/05-immunity-kernel-and-deploy.md) |
| 06 | [ZEO-Architect patterns](tutorials/06-zeo-architect-patterns.md) |
| 07 | [Formon cycle pipeline](tutorials/07-formon-cycle-pipeline.md) |

## GUI / Utah-Flux tutorial track (08–12)

| # | Tutorial | Example |
|---|----------|---------|
| 08 | [Utah-Flux intro](tutorials/gui/08-utah-flux-intro.md) | `examples/gui/utah_flux_hello.py` |
| 09 | [Project manager app](tutorials/gui/09-project-manager-app.md) | `examples/gui/project_manager_app.py` |
| 10 | [Image generator app](tutorials/gui/10-image-generator-app.md) | `examples/gui/image_generator_app.py` |
| 11 | [Local knowledge chatbot](tutorials/gui/11-local-knowledge-chatbot.md) | `examples/gui/local_kb_chatbot.py` |
| 12 | [Cloud knowledge chatbot](tutorials/gui/12-cloud-knowledge-chatbot.md) | `examples/gui/cloud_kb_chatbot.py` |

Role companions: **GUI-08** … **GUI-12** in each `audiences/roles/*.md` file.

## Core concepts

- **`UtahFlux`** — declarative desktop GUI (tkinter); templates for PM, images, chatbots.
- **`LocalKnowledgeBridge` / `CloudKnowledgeBridge`** — offline vs API knowledge for chatbots.
- **`LazarusCodeSynthesizer`** — rewrites functions with `; wishes: ...`.
- **`UtahSingularityNexus.execute_formon_cycle`** — unified ZEO pipeline.
- **`OmniGlass` / `UtahNotebook`** — UI projection and project compiler → flux scaffold.

## Operational safety

- Review all generated patches before commit.
- Use branch-scoped watch mode in large repos.
- Set `UTAH_CLOUD_KB_API_KEY` only in secure environments for GUI-12.
