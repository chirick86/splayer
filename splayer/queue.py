from .catalog import resolve_track_uris_for_add
from .spotify import get_client, get_target_device, spotify_call


def _format_track(track):
    return f'{track["artists"][0]["name"]} - {track["name"]}'


def show_queue():
    queue = spotify_call(get_client().queue)
    if not queue:
        return

    current = queue.get("currently_playing")
    print(f"Now: {_format_track(current)}" if current else "Now: None")

    items = queue.get("queue", [])
    if not items:
        print("Queue is empty")
        return

    print("\nQueue:")
    for i, track in enumerate(items, 1):
        print(f"{i}. {_format_track(track)}")


def add_queue(track_ref):
    sp = get_client()
    device = get_target_device()
    track_uris = resolve_track_uris_for_add(track_ref, sp=sp)

    for track_uri in track_uris:
        spotify_call(sp.add_to_queue, track_uri, device_id=device)

    print(f"Added {len(track_uris)} track(s) to queue")
