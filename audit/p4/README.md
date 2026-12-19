# P4 full-install / skin matrix

Tool: `C:\OpenCode\mp-tools\audit_p4.py`

Full clients are built from the clean 1.39 bases and contain all packages whose
P3 status is `pass` (76 packages, 0 install errors):

- `C:\OpenCode\audit-full-x64`
- `C:\OpenCode\audit-full-x86`

`audit_p4.py` rewrites `MediaPortalDirs.xml` in the full client to its own `data`
folder (the copied base file still pointed at `audit-base-*`) and changes the skin
name in `data/MediaPortal.xml` while keeping the config above the MediaPortal
10 kB threshold. Every run records the `Main: Skin is ...` log line to prove the
selected skin was actually loaded.

## Matrix (2026-12-19)

All 9 selectable skin roots (the others only contain plugin files, no
`references.xml`/`fonts.xml` and are not offered by MediaPortal) render Basic
Home on both architectures at 1952x1148:

| Skin | x64 screenshot / log errors | x86 screenshot / log errors |
|---|---|---|
| Apollo | 595,675 B / 5 | 595,232 B / 6 |
| Ares | 1,106,705 B / 5 | 1,105,557 B / 6 |
| Avalon | 1,077,818 B / 5 | 1,077,281 B / 6 |
| Backdrop | 2,957,506 B / 5 | 2,954,397 B / 6 |
| DefaultWideHD | 1,146,552 B / 11 | 1,162,771 B / 12 |
| mustayaluca | 1,822,731 B / 5 | 1,822,701 B / 6 |
| StreamedMP | 2,380,379 B / 5 | 2,347,170 B / 6 |
| Titan | 1,659,770 B / 5 | 1,660,169 B / 6 |
| Xtreme | 1,214,199 B / 5 | 1,231,118 B / 5 |

Screenshots and per-run JSON: `audit/p4/{x64,x86}-<Skin>.png|json`.
Contact sheet: `audit/p4/contact-x64.png`.

## Baseline log errors in the full install

All runs share the same full-install baseline errors (not skin related):

- `FRITZ!Box Manager: LocalizeStrings ... language\FritzBox Manager doesn't exist`
- `Error initializing window:MPlayer.MPlayer_GUIPlugin ... MPlayer_ExtPlayer.xml`
- `Could not decrypt config string!` (mpNZB/mptransmission config)
- `AtmoLight: AtmoWinHandler - AtmoWinA.exe not found!`
- `FRITZ!Box Manager: FritzBox: Connecting failed: Socket Exception`
- x86 only: `FilterChecker ... TsReader.ax` (clean baseline)

DefaultWideHD adds the 6 stock `videoOverlay.xml`/`musicOverlay.xml` type
errors that reproduce in the untouched MediaPortal 1.39 skin.

## Finding fixed in this matrix

MovingPictures 1.9.0.1 installed 241 copies of stock Titan 1.39 skin files
(including an older `references.xml` and `DialogPinCode.xml`) and overwrote the
installed Titan skin, which produced a `GUIButtonControl.Render`
NullReferenceException loop on Basic Home. MovingPictures 1.9.0.2 (release
published) filters those files via `packaging/stock_titan_1.39.txt`, ships only
the 56 plugin-specific Titan files and no longer installs `NLog.dll`; the full
clients were rebuilt and the matrix above was captured afterwards.

## Collision review

`collisions.md` lists 24 cross-package content conflicts. The matrix shows no
Basic Home regression from them: TitanExtended overwrites 27 stock Titan helper
files by design (add-on for Titan), mvCentral/GUIWikipedia/WorldNews install
their own window XML/hover images, MyVideoImporter ships two common include XMLs.
They remain documented; no skin files were stripped.
