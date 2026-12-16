from .spotify import ensure_device, get_client, spotify_call


def _playback_command(method_name):
    sp = get_client()
    spotify_call(getattr(sp, method_name), device_id=ensure_device())


def play():
    _playback_command("start_playback")


def pause():
    _playback_command("pause_playback")


def next_track():
    _playback_command("next_track")


def previous_track():
    _playback_command("previous_track")


def toggle():
    playback = spotify_call(get_client().current_playback)
    if playback and playback["is_playing"]:
        pause()
    else:
        play()


def set_volume(value):
    sp = get_client()
    spotify_call(sp.volume, value, device_id=ensure_device())


def _current_device():
    playback = spotify_call(get_client().current_playback)
    if not playback or not playback.get("device"):
        print("No active device")
        return None
    return playback["device"]


def change_volume(delta):
    device = _current_device()
    if device:
        set_volume(max(0, min(100, device["volume_percent"] + delta)))


def print_volume():
    device = _current_device()
    if device:
        print(f'Volume: {device["volume_percent"]}%')
