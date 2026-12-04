# odysseus-apps.github.io

The website for [Odysseus](https://github.com/odysseus-apps/odysseus-android): a landing page in English and Arabic, and the two small pages that open the app from a link.

| Path | What it is |
|---|---|
| `/` and `/ar/` | Landing page: download, install steps, features, security and permissions |
| `/p#<token>` and `/u#<code>` | Forward a pairing or untie link into the app. The part after `#` stays in the browser and is never sent to a server |
| `/.well-known/assetlinks.json` | Lets Android open these links straight in the app |

Static files only. No analytics, no cookies, no outside scripts, fonts or images; a strict content-security policy is set on every page.

`tools/generate.py` writes the four HTML pages (`python3 tools/generate.py`). Edit the text there, not in the HTML.

Licence: GPL-3.0 (see `LICENSE`). The font is IBM Plex Sans Arabic, under the SIL Open Font License (`assets/fonts/OFL.txt`).
