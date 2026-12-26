# 🪐 Orion Browser

A small black web browser I built with Python and PyQt6.

I started it because I wanted to understand how a browser window actually works: tabs, the address bar, history and all the little things you don’t think about until you have to make them yourself. It’s not trying to replace Firefox or Chrome. It’s my learning project, and I like how it turned out.

## What it can do

- Tabs, back, forward, reload and home
- Search Google or type an address in the same bar
- Bookmarks and history
- Downloads, find on page, zoom, fullscreen video
- A built-in PDF viewer
- A black start page with a floating white Saturn

## Download

Grab the latest version from [Releases](https://github.com/datagavtadze/orion-browser/releases).

**Windows:** run `Orion.exe`. It isn’t signed, so Windows may warn you.

**Ubuntu / Debian:**

```bash
sudo apt install ./orion-browser_*_all.deb
```

**Fedora:**

```bash
sudo dnf install ./orion-browser-*.noarch.rpm
```

**Arch / CachyOS:**

```bash
git clone https://github.com/datagavtadze/orion-browser
cd orion-browser/packaging
makepkg -si
```

## Run from source

You need Python 3, PyQt6 and PyQt6 WebEngine.

```bash
python main.py
```

## Shortcuts

| Keys | Action |
|---|---|
| `Ctrl+T` / `Ctrl+W` | New tab / close tab |
| `Ctrl+L` | Jump to the address bar |
| `Ctrl+D` | Bookmark this page |
| `Ctrl+H` | History |
| `Ctrl+F` | Find on page |
| `Ctrl` `+` / `-` / `0` | Zoom in / out / reset |

## What doesn’t work (yet)

- No password manager
- No camera or microphone
- Netflix and other protected video won’t play
- Some sites, Google sign-in especially, may refuse to work

Please don’t use it for online banking. It hasn’t had any security review.

## Feedback

Found a bug or have an idea? Open an issue. I’m still learning, so advice is welcome.
