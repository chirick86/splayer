import json
import os
from pathlib import Path


def _app_dir():
    appdata = os.getenv("APPDATA")
    if appdata:
        return Path(appdata) / "splayer"

    xdg_config = os.getenv("XDG_CONFIG_HOME")
    base = Path(xdg_config) if xdg_config else Path.home() / ".config"
    return base / "splayer"


APP_DIR = _app_dir()
CONFIG_FILE = APP_DIR / "config.json"
TOKEN_FILE = APP_DIR / "token.cache"


def ensure_dir():
    APP_DIR.mkdir(parents=True, exist_ok=True)


def load_config():
    if not CONFIG_FILE.exists():
        return {}

    with CONFIG_FILE.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_config(data):
    ensure_dir()

    with CONFIG_FILE.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


def update_config(data):
    config = load_config()
    config.update(data)
    save_config(config)
