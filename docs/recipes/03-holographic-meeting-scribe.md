# Recipe 03: Holographic Meeting Scribe

Multimodal meeting capture with deictic grounding.

## Audience lens

| Role | Takeaway |
|------|----------|
| **Child** | The scribe knows what "this" means on screen. |
| **CEO** | Richer meeting records for compliance/search. |
| **Professor** | Multimodal alignment lab (audio + vision). |
| **Developer** | `HolographicStenographer.process_omni_stream`. |
| **Front-end** | Display anchors in flux multiline output. |
| **ML engineer** | Replace simulated buffers with real STT + frame pipeline. |
| **Data scientist** | Export JSONL utterances for NLP analysis. |
| **PM** | User story: "link speech to screen context." |
| **DevOps** | Stream ingestion via your media bus, not this stub. |
| **Enterprise architect** | PII redaction before `OmniRetina` paths. |
| **Non-technical** | Smart meeting notes that know what you pointed at. |
| **Technical user** | Chain `CymaticResonator` + `OmniscientOverlay.broadcast_vision`. |

## Code

```python
import utah

app = utah.UtahApp("Omni_Scribe")
steno = utah.HolographicStenographer()

audio_stream = b"We need to fix this function right here."
visual_screen_buffer = "screen_capture_frame_1.png"

utterance = steno.process_omni_stream(audio_stream, visual_screen_buffer)
print(utterance)
```

## Flux viewer

```python
from utah import UtahFlux

flux = UtahFlux("Meeting Scribe", intent="Live utterance + anchor view")
flux.multiline_output("Transcript", "tx", height=16)
flux.button("Simulate utterance", lambda f: f.set("tx", utterance))
flux.run()
```
