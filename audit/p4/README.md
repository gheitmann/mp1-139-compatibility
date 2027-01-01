# P4 full-install / skin matrix

Date: 2026-12-21

Full clients `audit-full-x64` and `audit-full-x86` are rebuilt from the clean 1.39 bases with all 98 P3-pass audit packages plus the ported and official extra skins (all 98 P3-pass audit packages plus the extra skins below, 0 install errors per arch).

Extra skin packages:

- aMPed 4.1.0.0 (1080p)
- TITANIUS 1.8.0.2
- MayaHD 1.8.0.3
- Maya 1.0.1.1
- Athena 1.1.0.999
- Black Glass 2.8.1.999
- Frames 1.4.2.999
- Reflex 0.0.1.4
- Black & White 1080 1.6.0.999
- Fidelity 1.4.1.2
- X-Factor 1.0.1.0
- CLR 1.1.1.0
- Xface 1.0.1.999
- StreamedMP MOD 3.1.3495.1000 (overlay over StreamedMP 3.2.3)
- XtremeExtensionPack 1.3.0.999 (overlay over Xtreme 1.9.2)
- Official PureVisionHD 1080 12.6, PureVisionHD 1080 XMAS 2026 and LCARS 11.5 (tested as published, not forked)

## Matrix results (26 selectable skin roots, x64 + x86: 26 pass)

| Skin root | x64 | x86 | Notes |
|---|---|---|---|
| aMPed | pass | pass | theme aMPed; fanart row visible after startup completes; log errors x64 36 / x86 37 |
| Apollo | pass | pass | Basic Home tiles; log errors x64 8 / x86 10 |
| Ares | pass | pass | icon tiles; log errors x64 8 / x86 9 |
| Athena | pass | pass | tiles/posters; log errors x64 9 / x86 10 |
| Avallanche | pass | pass | tabs and home content; log errors x64 34 / x86 9 |
| Avalon | pass | pass | vertical menu + weather strip; log errors x64 34 / x86 35 |
| Backdrop | pass | pass | bottom tile menu; log errors x64 31 / x86 27 |
| Black Glass | pass | pass | collage Basic Home; log errors x64 8 / x86 64 |
| Black & White 1080 | pass | pass | three-row Basic Home menu, monitor; refreshed after baseline cleanup; log errors 0 / 0 |
| CLR | pass | pass | tabs and Pictures panel; log errors x64 9 / x86 10 |
| DefaultWideHD | pass | pass | stock 1.39 skin with bottom menu; log errors x64 40 / x86 41 |
| Fidelity 1.4 | pass | pass | My TV icon menu; no skin log errors; log errors x64 13 / x86 14 |
| Frames | pass | pass | icon dock; My TV selected; log errors x64 35 / x86 36 |
| LCARS | pass | pass | LCARS frame/menu; log errors x64 9 / x86 10 |
| Maya | pass | pass | dynamic Legacy plugin menu; log errors x64 11 / x86 12 |
| MayaHD | pass | pass | dynamic plugin menu overlay; log errors x64 9 / x86 10 |
| mustayaluca | pass | pass | bottom text menu; log errors x64 9 / x86 9 |
| PureVisionHD 1080 XMAS 2026 | pass | pass | BasicHome layout Horizontal (scroll); gift-box tiles; log errors x64 34 / x86 35 |
| PureVisionHD 1080 | pass | pass | BasicHome layout Horizontal (scroll); tiles; log errors x64 34 / x86 35 |
| Reflex | pass | pass | dynamic Legacy plugin menu; log errors x64 11 / x86 12 |
| StreamedMP | pass | pass | StreamedMP 3.2.3 + StreamedMP MOD 3.1.3495.1000 overlay; log errors x64 34 / x86 35 |
| Titan | pass | pass | stock 1.39 skin; log errors x64 34 / x86 35 |
| TITANIUS | pass | pass | tile menu; log errors x64 8 / x86 9 |
| Xface | pass | pass | My TV tabs and 3D icons; log errors x64 9 / x86 11 |
| XFactor | pass | pass | bottom tile menu; dark fanart background without FanartHandler; log errors x64 10 / x86 11 |
| Xtreme | pass | pass | Xtreme 1.9.2 + XtremeExtensionPack overlay; log errors x64 34 / x86 35 |

All 26 selectable roots render a usable Basic Home on x64 and x86. Screenshots and JSON records are in this directory (`x64-*.png`, `x86-*.png`, `x64-*.json`, `x86-*.json`); contact sheets `contact-x64.png` / `contact-x86.png`. Screenshot dimensions follow the native skin resolution: 1952x1148 for 1080p skins, 1398x835 for 1366x768 skins (Maya, Xface) and 1312x788 for 1280x720 skins (Black Glass, CLR, Fidelity 1.4, Frames, XFactor); all are full-window captures.

Notes:
- PureVisionHD 1080 / XMAS 2026 SkinSettings.xml set to BasicHome layout `Horizontal (scroll)` in both full clients (the package default `Horizon` leaves Basic Home empty).
- Full clients now load 115 packages; screenshots were taken with a 50 s wait so startup plugins finish before capture.
- Port defects found and fixed during this matrix pass: legacy `<type>togglebutton</type>` controls in Fidelity, Reflex, Maya, X-Factor and CLR mapped to `<type>button</type>` (new package releases); StreamedMP MOD rebuilt to install into `%Skin%\StreamedMP` instead of a separate `StreamedMP MOD` folder; Fidelity progress1/duplicate IDs and Reflex missing warning-icon.png cleaned up (Fidelity 1.4.1.2, Reflex 0.0.1.4).
- The archived matrix JSON files with higher error counts were recorded before the P4 baseline cleanup below; after `clean_full()` and the 32-bit TsReader.ax installation the refreshed runs (Fidelity 1.4 and Black & White 1080, x64/x86) report 0 log errors. aMPed/TITANIUS/LCARS/PureVisionHD keep raw weather/plugin placeholders when optional plugins are unconfigured. Fidelity and Reflex cosmetic skin log errors found in the first matrix pass were fixed (Fidelity 1.4.1.2, Reflex 0.0.1.4). No fatal startup errors.

## Baseline log cleanup (2026-12-21)

`audit_p4.clean_full()` now runs automatically after full-client installation. In the P4
full clients only (the 98-package audit clients are unchanged) it disables optional or
environment-dependent plugins that produced startup log noise: AtmoLight (no AtmoWinA.exe),
FRITZ!Box Manager (no router/localization), WifiRemote (no Bonjour/encrypted settings),
mptransmission (saved encrypted test settings), the leftover NetworkDriveReconnector Y:
fixture, HID input mappings, and the PowerScheduler `RebootConfig` value. Verified on
skin Fidelity 1.4 after building the 32-bit TsReader.ax from the MediaPortal-1
Release_1.39.0 source and installing it into audit-base-x86, audit-full-x86 and
runtime-test-x86: x64 log errors 0 and x86 log errors 0 (`FilterChecker: Found
TsReader.ax from 21.12.2026 located at C:\OpenCode\audit-base-x86\TsReader.ax`).
Error counts in the archived matrix JSON files are from the pre-cleanup runs; skin
screenshots and pass status are unchanged. Fidelity x64/x86 JSON/PNG were refreshed
after the cleanup and both report 0 log errors.

Backdrop 1.39.0.63 re-check (2027-01-01): the package was installed over 1.39.0.62 in
both full clients; x64 and x86 start on the Backdrop skin and render Basic Home.
Captures `x64-Backdrop-1.39.0.63.png` (1024x626 windowed) and `x86-Backdrop-1.39.0.63.png`
(1745x1031 windowed) with JSON beside them. Log errors x64 8 / x86 4 are environment
noise (IMDBfetcher script missing, x86-only editor DLLs BadImageFormat in the x64 client,
LatestMediaHandler GetAsDateTime); no skin errors. The 2026-12-21 matrix screenshots
(`x64-Backdrop.png`, `x86-Backdrop.png`, 1952x1148) stay in place.
