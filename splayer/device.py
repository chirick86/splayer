from .config import update_config
from .spotify import get_active_device, get_devices, get_forced_device


def get_current():
    return get_active_device()


def get_last():
    device_id = get_forced_device()
    if not device_id:
        return None

    for device in get_devices():
        if device["id"] == device_id:
            return device
    return None


def force_current():
    device = get_current()
    if not device:
        raise RuntimeError("No active device")

    update_config({"forced_device_id": device["id"]})
    return device
