"""Project manager desktop app — run: python examples/gui/project_manager_app.py"""
from utah import UtahFlux


def main() -> None:
    UtahFlux.project_manager_template(workspace=".").run()


if __name__ == "__main__":
    main()
