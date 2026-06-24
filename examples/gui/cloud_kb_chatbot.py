"""Chatbot with cloud knowledge API + offline fallback — run: python examples/gui/cloud_kb_chatbot.py"""
import os

from utah import CloudKnowledgeBridge, UtahFlux

# Point to your knowledge API or a mock server; falls back to Akashic when unreachable.
ENDPOINT = os.environ.get("UTAH_CLOUD_KB_URL", "https://api.example.com/knowledge/v1")


def main() -> None:
    bridge = CloudKnowledgeBridge(endpoint_url=ENDPOINT)
    UtahFlux.chatbot_template(
        title="Utah Flux — Cloud Knowledge Chatbot",
        knowledge_bridge=bridge,
    ).run()


if __name__ == "__main__":
    main()
