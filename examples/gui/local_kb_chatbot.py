"""Offline chatbot with local knowledge base — run: python examples/gui/local_kb_chatbot.py"""
import os

from utah import LocalKnowledgeBridge, UtahFlux


def main() -> None:
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    bridge = LocalKnowledgeBridge(workspace_root=root)
    bridge.index(extensions=[".py", ".md", ".json"])
    UtahFlux.chatbot_template(
        title="Utah Flux — Local Knowledge Chatbot",
        knowledge_bridge=bridge,
    ).run()


if __name__ == "__main__":
    main()
