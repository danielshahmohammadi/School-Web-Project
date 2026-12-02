from pathlib import Path

import yaml


BASE_DIR = Path(__file__).resolve().parent.parent


def navigation(request):
    navigation_file = BASE_DIR / "data" / "navigation.yaml"
    try:
        with navigation_file.open("r", encoding="utf-8") as file:
            data = yaml.safe_load(file) or {}
    except (OSError, yaml.YAMLError):
        data = {}
    return {
        "menu": data.get("menu", []),
        "categories": data.get("categories", []),
    }
