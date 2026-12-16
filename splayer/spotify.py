import subprocess
import time

import spotipy
from spotipy.exceptions import SpotifyException

from .auth import get_auth
from .config import TOKEN_FILE, load_config


def get_client():
    return spotipy.Spotify(auth_manager=get_auth())


def spotify_call(func, *args, **kwargs):
    try:
        return func(*args, **kwargs)
    except SpotifyException as e:
        if e.http_status == 404 and "NO_ACTIVE_DEVICE" in str(e):
            print("No active Spotify device found")
            print("Run Spotify or set device with: splayer device --force")
            return None
        if e.http_status == 403:
            print("Spotify error: forbidden request")
            print(
                "If this is a playlist action, re-run `splayer auth` to refresh "
                f"scopes or delete the cached token: {TOKEN_FILE}"
            )
            return None
        print(f"Spotify error: {e}")
        return None


def get_devices():
    return get_client().devices()["devices"]


def get_forced_device():
    return load_config().get("forced_device_id")


def get_active_device():
    for device in get_devices():
        if device["is_active"]:
            return device
    return None


def get_target_device():
    forced = get_forced_device()
    if forced:
        return forced
    active = get_active_device()
    return active["id"] if active else None


def _device_available(device_id):
    return device_id in [d["id"] for d in get_devices()]


def start_spotify():
    try:
        subprocess.Popen(["spotify"])
    except OSError:
        return False
    time.sleep(1)
    return True


def ensure_device():
    device = get_target_device()
    if _device_available(device):
        return device

    if not start_spotify():
        return None

    for _ in range(5):
        time.sleep(2)
        if _device_available(device):
            return device
    return None
