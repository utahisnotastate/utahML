"""Image generator desktop app — run: python examples/gui/image_generator_app.py"""
from utah import UtahFlux


def main() -> None:
    UtahFlux.image_generator_template(latent_dim=128).run()


if __name__ == "__main__":
    main()
