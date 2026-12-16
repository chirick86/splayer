from spotipy.oauth2 import SpotifyOAuth

from .config import TOKEN_FILE, ensure_dir, load_config, update_config

SCOPES = [
    "user-read-playback-state",
    "user-modify-playback-state",
    "user-read-currently-playing",
    "playlist-read-private",
    "playlist-modify-private",
    "playlist-modify-public",
]


def setup(client_id, client_secret, redirect_uri):
    update_config({
        "client_id": client_id,
        "client_secret": client_secret,
        "redirect_uri": redirect_uri,
    })


def get_auth():
    config = load_config()

    if not config.get("client_id"):
        raise RuntimeError(
            "Spotify credentials not configured. Run: splayer auth "
            "--client-id <id> --client-secret <secret> --redirect-uri <uri>"
        )

    ensure_dir()

    return SpotifyOAuth(
        client_id=config["client_id"],
        client_secret=config["client_secret"],
        redirect_uri=config["redirect_uri"],
        scope=" ".join(SCOPES),
        cache_path=str(TOKEN_FILE),
    )


def authenticate():
    return get_auth().get_access_token(as_dict=False)
