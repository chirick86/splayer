# Splayer

Splayer is a small command line player for Spotify built on top of
[Spotipy](https://github.com/spotipy-dev/spotipy). It controls playback,
volume, the queue and your playlists straight from the terminal.

> Playback control requires a Spotify Premium account.

## Installation

```bash
pip install splayer
```

or, as an isolated tool:

```bash
uv tool install splayer
# or
pipx install splayer
```

Python 3.10+ is required.

## Setup

1. Open the [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
   and create an app.
2. Add a redirect URI to the app, for example `http://127.0.0.1:8888/callback`.
3. Save the credentials and log in:

```bash
splayer auth --client-id <CLIENT_ID> --client-secret <CLIENT_SECRET> --redirect-uri http://127.0.0.1:8888/callback
```

A browser window opens to grant access. After that, run `splayer auth` without
arguments whenever you need to log in again.

Settings and the access token are stored in:

- Windows: `%APPDATA%\splayer\`
- Linux / macOS: `$XDG_CONFIG_HOME/splayer/` (defaults to `~/.config/splayer/`)

## Usage

```text
splayer play | pause | toggle      Playback control
splayer next | prev                Skip tracks
splayer vol [50 | +10 | -10]       Show or change volume (--up / --down)
splayer status                     Current track, device and playlist
splayer search <query>             Search artists, albums and tracks
splayer queue [--add <query>]      Show the queue or add tracks to it
splayer list                       List your playlists
splayer list <playlist>            Play a playlist by index, name or URI
splayer device [--force | --last]  Show or pin the playback device
```

Short aliases: `n` (next), `v` (vol), `a` (auth), `s` (search), `l` (list),
`q` (queue), `i` (status), `d` (device).

### Search

```bash
splayer s Nirvana - Smells Like Teen Spirit
splayer s --artist nirvana
splayer s --album https://open.spotify.com/album/...
splayer s --track spotify:track:...
splayer s --uri spotify:artist:...
```

### Playlists

```bash
splayer list --new "Road trip"            # create a private playlist
splayer list --default "Road trip"        # set the default playlist
splayer list --add "Song name"            # add to the current or default playlist
splayer list "Road trip" --add spotify:album:...
splayer list --add-album "Album name"
splayer list --add-current "Road trip"    # add the track that is playing now
splayer list --add-uris uris.txt          # add URIs from a file (one per line, # for comments)
splayer list --tracks "Road trip"
```

When both a current and a default playlist exist, Splayer asks which one to use.

Run `splayer <command> -h` for the full list of options.

## Development

```bash
git clone https://github.com/chirick86/splayer.git
cd splayer
pip install -e .
```
