# Recipe 02: Five-Minute Hedge Fund

Data → model → swarm → UI in one script.

## Audience lens

| Role | Takeaway |
|------|----------|
| **Child** | Robots in a boardroom pick the best plan together. |
| **CEO** | Rapid financial analysis demo for stakeholders. |
| **Professor** | Multi-agent coordination without message-passing homework. |
| **Developer** | `SemanticFluid` → `OntologicalForge` → `CognitiveSwarm` → `OmniGlass`. |
| **Front-end** | `OmniGlass.expose(..., use_flux=True)` for desktop terminal UI. |
| **ML engineer** | Replace `OntologicalForge` with your trained checkpoint. |
| **Data scientist** | Swap `SemanticFluid` for `DataManifest.from_source`. |
| **PM** | Demo script for investor meetings — not production trading. |
| **DevOps** | Containerize; no watcher in trading path. |
| **Enterprise architect** | Keep execution/OMS separate; use as research sandbox. |
| **Non-technical** | Spreadsheet in, strategy out, pretty screen. |
| **Technical user** | Bind `execute_formon_cycle` instead of swarm for unified manifest. |

## Code

```python
import utah

app = utah.UtahApp("Quantum_Capital_Firm")

market_data = utah.SemanticFluid("10_years_financials.csv")
market_data.purify("Standardize currency and impute missing days.")

oracle = utah.OntologicalForge.cast_model(
    fluid_data=market_data,
    target_objective="Predict VIX spikes 48 hours in advance.",
)

firm = utah.CognitiveSwarm("The_Boardroom")
firm.bind_agent("Macro-Economist")
firm.bind_agent("HFT Trader")

def execute_daily_operations(current_market_state: str):
    future_state = oracle.manifest(current_market_state)
    strategy = firm.manifest_solution(
        f"Optimize capital deployment for: {future_state}"
    )
    return utah.OmniGlass.expose(
        strategy,
        intent_description="Bloomberg-style terminal",
        use_flux=True,
    )

if __name__ == "__main__":
    app.synthesize(execute_daily_operations, "Inflation at 3.2%.")
```

## Flux upgrade

See [Recipe 05](05-formon-dashboard-flux.md) for full `UtahFlux` dashboard.
