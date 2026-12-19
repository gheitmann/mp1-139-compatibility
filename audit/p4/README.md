# P4 full-install / skin matrix

Tool: `C:\OpenCode\mp-tools\audit_p4.py`

Full clients are built from the clean 1.39 bases and contain all packages whose
P3 status is `pass` (82 P3-pass packages, 0 install errors; MusicInfoHandler 2.0.0.4,
WifiRemote 0.8.5.2026 and LatestMediaHandler 2.5.0.2026 included):

- `C:\OpenCode\audit-full-x64`
- `C:\OpenCode\audit-full-x86`

`audit_p4.py` rewrites `MediaPortalDirs.xml` in the full client to its own `data`
folder (the copied base file still pointed at `audit-base-*`) and changes the skin
name in `data/MediaPortal.xml` while keeping the config above the MediaPortal
10 kB threshold. Every run records the `Main: Skin is ...` log line to prove the
selected skin was actually loaded.

## Matrix (2026-12-19, 82-package full install)

Full clients rebuilt from the clean 1.39 bases with all 82 P3-pass packages
(WifiRemote 0.8.5.2026 and LatestMediaHandler 2.5.0.2026 added), 0 install
errors each. All 10 selectable skin roots (the others only contain plugin
files, no `references.xml`/`fonts.xml` and are not offered by MediaPortal)
render Basic Home on both architectures at 1952x1148:

| Skin | x64 screenshot / log errors | x86 screenshot / log errors |
|---|---|---|
| Apollo | 596,219 B / 9 | 593,966 B / 10 |
| Ares | 1,104,200 B / 9 | 1,104,119 B / 10 |
| Avallanche | 895,912 B / 199 | 897,197 B / 10 |
| Avalon | 1,074,205 B / 49 | 1,074,718 B / 10 |
| Backdrop | 2,956,034 B / 9 | 3,372,601 B / 10 |
| DefaultWideHD | 1,146,288 B / 15 | 1,317,397 B / 16 |
| mustayaluca | 1,820,448 B / 9 | 1,822,058 B / 10 |
| StreamedMP | 2,378,686 B / 9 | 2,346,733 B / 132 |
| Titan | 1,657,880 B / 9 | 1,668,764 B / 10 |
| Xtreme | 1,340,696 B / 9 | 1,213,682 B / 10 |

Screenshots and per-run JSON: `audit/p4/{x64,x86}-<Skin>.png|json`.
Contact sheet: `audit/p4/contact-x64.png`.

The 7 plugin-only skin folders without `references.xml`/`fonts.xml` (Blue3,
Blue3wide, DefaultWide, Generic, MayaHD, PureVisionHD 1080, PureVisionHD 1080
XMAS 2025) were also run on x64+x86; MediaPortal logs the configured name but
they are not selectable in Configuration and are not part of the matrix.

## Baseline log errors in the full install

All runs share the same full-install baseline errors (not skin related):

- `FRITZ!Box Manager: LocalizeStrings ... language\FritzBox Manager doesn't exist`
- `Error initializing window:MPlayer.MPlayer_GUIPlugin ... MPlayer_ExtPlayer.xml`
- `Could not decrypt config string!` (mpNZB/mptransmission config)
- `AtmoLight: AtmoWinHandler - AtmoWinA.exe not found!`
- `FRITZ!Box Manager: FritzBox: Connecting failed: Socket Exception`
- WifiRemote: 3 x `[WIFI_REMOTE] Could not decrypt config string!` and
  `Bonjour enabled but not installed!` (no encrypted password configured, no
  Bonjour on the host)
- x86 only: `FilterChecker ... TsReader.ax` (clean baseline)

DefaultWideHD adds the 6 stock `videoOverlay.xml`/`musicOverlay.xml` type
errors that reproduce in the untouched MediaPortal 1.39 skin.

Occasional `InputDevices - WndProc - exception caught from InputDevice:
MediaPortal.InputDevices.HidListener` lines (Avallanche x64 199, Avalon x64 49,
StreamedMP x86 132 in this capture) are MP RawInput/HID noise on WM_INPUT, not
skin errors; the same lines occur in clean single-package ShortCuter runs.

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
(SHA-256 `78b2b21deff4` / `f075fcea189a`). The other 9 skin roots do not use the
Titan folder and are unaffected by the removed files.

FileExplorer 1.7.0.999 (P1-P3 pass 2026-12-19) was then added to the package set:
both full clients were rebuilt from the clean bases with all 77 P3-pass packages
(0 install errors) and the complete 9-skin matrix above was captured again on
x64 and x86 (18 screenshots). FileExplorer ships skin files for Titan, Default
and DefaultWide; the Titan and DefaultWideHD rows cover them, and no run shows a
skin render exception.

Avallanche 1.6.1.0 (P1+P3 pass 2026-12-19; P0 stays fail on the kept
AvallancheEditor.dll legacy optional assembly references) was added to both full
clients with `audit_p4.py --build` (78 P3-pass packages, 0 install errors) and
the full 10-skin matrix above was re-captured on x64 and x86 (20 screenshots).
All 10 runs log the matching `Main: Skin is ...` line and reach Basic Home at
1952x1148; the Avallanche screenshots show the skin Basic Home (Home header,
clock, EXIT button, horizontal menu Music / Weather / OnlineVideo / LiveTV /
Video). Unresolved `#latestMediaHandler.tvrecordings.*` and `#WorldWeather.*`
labels in the Avallanche widgets are a property-data gap (LatestMediaHandler is
not installed, WorldWeather has no configured location), not a skin render
exception.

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
