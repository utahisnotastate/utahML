"""Minimal UtahFlux hello — run: python examples/gui/utah_flux_hello.py"""
from utah import UtahFlux


def main() -> None:
    flux = UtahFlux("Hello Utah-Flux", intent="Your first intent-driven desktop surface.")
    flux.multiline_output("Greeting", "greeting", height=6)
    flux.button(
        "Say hello",
        lambda f: f.set("greeting", "Welcome to Utah-Flux.\nBind nexus, engines, and knowledge bridges here."),
    )
    flux.status_bar()
    flux.run()


if __name__ == "__main__":
    main()
