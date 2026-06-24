# Recipe 01: Immortal Web Scraper

Self-healing scraper combining `OmniRetina`, `UtahApp`, and `LazarusDaemon`.

## Audience lens

| Role | Takeaway |
|------|----------|
| **Child** | The scraper fixes its own typos when it crashes. |
| **CEO** | Less downtime on brittle data harvest scripts. |
| **Professor** | Case study in exception-driven program repair. |
| **Developer** | `NameError` → AST patch via global daemon. |
| **Front-end** | N/A — backend recipe; pair with flux dashboard recipe 05. |
| **ML engineer** | Visual `OmniRetina.observe` as unstructured ingest. |
| **Data scientist** | Raw observe output → your parsing pipeline. |
| **PM** | Pilot on non-critical scrapers first. |
| **DevOps** | Do not enable Lazarus file rewrite in prod without review gates. |
| **Enterprise architect** | Hybrid: conventional scraper + Lazarus dev tier only. |
| **Non-technical** | Robot that heals itself when it trips. |
| **Technical user** | Compose with `ImmunityKernel(target_module=...)` for scoped heal. |

## Code

```python
import utah

app = utah.UtahApp("Immortal_Data_Harvester")

def harvest_intelligence():
    raw_truths = utah.OmniRetina.observe("https://example.com")
    # INTENTIONAL BUG: triggers Lazarus NameError healing
    print("Extracted Data:", raw_truth)  # noqa: typo — raw_truths

if __name__ == "__main__":
    harvest_intelligence()
```

## Run with healing

```bash
python recipe_scraper.py   # first run may heal and restart
```

## Conventional alternative

Try/except + manual fix + redeploy. See `docs/technical/conventional-vs-utahml.md` §7.

## Extensions

- Log to `HighDensityTelemetryLogger` on each successful harvest.
- Wrap in `LazarusField.resurrect` for non-NameError failures.
