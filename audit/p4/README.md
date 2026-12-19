# P4 full-install / skin matrix

Tool: `C:\OpenCode\mp-tools\audit_p4.py`

Full clients are built from the clean 1.39 bases and contain all packages whose
P3 status is `pass` (77 packages, 0 install errors):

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
| Apollo | 595,074 B / 5 | 595,257 B / 5 |
| Ares | 1,105,724 B / 4 | 1,105,323 B / 5 |
| Avalon | 1,076,587 B / 5 | 1,073,643 B / 6 |
| Backdrop | 2,956,900 B / 5 | 2,953,594 B / 6 |
| DefaultWideHD | 1,146,540 B / 11 | 1,161,405 B / 12 |
| mustayaluca | 1,822,418 B / 5 | 1,822,648 B / 6 |
| StreamedMP | 2,380,112 B / 5 | 2,348,240 B / 6 |
| Titan | 1,659,484 B / 5 | 1,659,299 B / 6 |
| Xtreme | 1,204,847 B / 4 | 1,241,053 B / 5 |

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

TitanExtended 5.0.1.6 shipped 27 older copies of stock Titan 1.39 files
(`settings.xml`, `settings.menu.xml` and 25 `Media` images). Installing the
package replaced Titan's 1.39 Settings window with an older layout that
references an undefined `SettingsToggleButton` style and hardcodes the English
label `Extras`; the full clients carried that overwritten `settings.xml`
(SHA-256 `bb089c13097c`, 4427 B instead of the stock 3738 B file). TitanExtended
5.0.1.7 (release published) removes those 27 files, so the package is additive
only (177 files). Both full clients were rebuilt from the clean bases with all
76 packages (0 install errors); the Titan skin was re-run on x64 and x86 (row
above) and both clients keep the stock Titan `settings.xml`/`settings.menu.xml`
(SHA-256 `78b2b21deff4` / `f075fcea189a`). The other 8 skin roots do not use the
Titan folder and are unaffected by the removed files.

FileExplorer 1.7.0.999 (P1-P3 pass 2026-12-19) was then added to the package set:
both full clients were rebuilt from the clean bases with all 77 P3-pass packages
(0 install errors) and the complete 9-skin matrix above was captured again on
x64 and x86 (18 screenshots). FileExplorer ships skin files for Titan, Default
and DefaultWide; the Titan and DefaultWideHD rows cover them, and no run shows a
skin render exception.

## Collision review

`collisions.md` lists 24 cross-package content conflicts. The matrix shows no
Basic Home regression from them: TitanExtended's 27 stock Titan overwrites are
resolved in 5.0.1.7 (see above), mvCentral/GUIWikipedia/WorldNews install
their own window XML/hover images, MyVideoImporter ships two common include XMLs.

Systematic stock-overwrite scan 2026-12-19 (`audit/scratch/scan_stock_overwrites.py`,
result `audit/stock_overwrites.json`): every audit package payload under
`%Skin%\Titan\...` or `%Skin%\DefaultWideHD\...` whose path also exists in the
clean 1.39 stock skins was compared by SHA-256. 13 packages touch stock paths,
none overwrites a core stock file (`references.xml`, `fonts.xml`, `settings.xml`,
`settings.menu.xml`, Basic Home XML). The differing files are plugin-owned window
XMLs and plugin art (Titan: wikipedia.xml, WorldNews.xml, mvCentral.xml,
mvCentral.Playlist.xml, mytvFullScreen.xml, mytvhomeServer.xml,
Media/certification/TV-*.png, Media/hover_extensions.png,
Media/defaultSubtitlesFolder.png, Media/Logos/nosubtitles.png; DefaultWideHD:
ShowTimesGUI.xml, MyHexxagon.xml + Hexxagon art) or style-only variants of the
shared `Titan/DialogMultiSelect.xml` (Trakt 6.0.7.999: same window id 2100 and
the same 7 control ids/types as stock, only colours/positions differ).
MovingPictures 1.9.0.2 and TitanExtended 5.0.1.7 no longer appear in the scan.
They remain documented; no skin files were stripped.
