"""App catalogue for the Cryotap's Apps site.

To add an app: add an entry to APPS, then either
  - put its pages in tools/content/<slug>/{home,privacy,data-safety,terms,support}.html, or
  - give it "lead", "features", "permissions" and "support_faq" fields to get generated draft pages.
Then run:  python3 tools/build.py
"""

SITE_NAME = "Cryotap's Apps"
DEVELOPER = "Cryotap"
CONTACT = "mrdevcat@gmail.com"
PLAY_RUSTY = "https://play.google.com/store/apps/details?id=com.rustbrowser.app"
PLAY_FERROFILES = "https://play.google.com/store/apps/details?id=io.ferrofiles.app"
DRAFT_DATE = "15 December 2026"

APPS = [
    {
        "slug": "rusty",
        "name": "Rusty",
        "kind": "Web browser",
        "tagline": "A fast, private web browser with a built-in ad blocker, WireGuard VPN client and Chrome extension support.",
        "status": "available",
        "icon": "assets/icon-192.png",
        "accent": "#ff3347",
        "on_accent": "#ffffff",
        "download": PLAY_RUSTY,
        "platforms": "Android",
    },
    {
        "slug": "ferrofiles",
        "name": "FerroFiles",
        "kind": "File manager",
        "tagline": "A fast file manager with a built-in archive tool, written in Rust. On Android now, with Windows and Linux versions coming.",
        "status": "warning",
        "icon": "assets/ferrofiles-192.png",
        "square_icon": True,
        "accent": "#c9531a",
        "on_accent": "#ffffff",
        "download": PLAY_FERROFILES,
        "platforms": "Android, Windows and Linux soon",
    },
    {
        "slug": "rusting",
        "name": "Rusting",
        "kind": "Minecraft client",
        "tagline": "A Minecraft: Java Edition launcher and Fabric client written mostly in Rust. Not an official Minecraft product.",
        "status": "dev",
        "accent": "#c4622d",
        "on_accent": "#ffffff",
        "platforms": "Windows, macOS and Linux",
    },
]
