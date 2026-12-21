from __future__ import annotations

from pathlib import Path

from app.engine import ExpertSystemEngine
from app.gui import ExpertSystemApp
from app.i18n import ResourceManager


BASE_DIR = Path(__file__).resolve().parent


def main() -> None:
    resources = ResourceManager(
        resources_dir=BASE_DIR / "resources",
        default_language="en",
    )
    engine = ExpertSystemEngine(knowledge_dir=BASE_DIR / "knowledge")
    app = ExpertSystemApp(engine=engine, resources=resources)
    app.run()


if __name__ == "__main__":
    main()
