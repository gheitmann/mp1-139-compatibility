# P4 full-install / skin matrix

Date: 2026-12-20 10:14

Full clients audit-full-x64 and audit-full-x86 contain all 98 P3-pass packages
(0 install errors each) plus the six extra 1.39 skins added to this matrix:

- Ported/extra skin packages: aMPed 4.1.0, TITANIUS 1.8.0.0, MayaHD 1.8.0.0
- Official upstream packages (tested as published, not forked):
  - PureVisionHD 1080 12.6 (SHA-256 `921f63803ddef05bc34db0794ae5333a0bd42667fd681bd7efe6450866dcfcde`)
  - PureVisionHD 1080 Xmas 2026 (SHA-256 `5e2b05fa570f773be19ef06f17f51651619894ef67d4030cafb12a2dc0119bd5`)
  - LCARS 11.5 (SHA-256 `3b7d6f94bcfffee0a90cc82a09231c7226ba283400bc155d510e57302f592cf3`)

x64/x86 installed file counts: aMPed 2630, TITANIUS 2592, MayaHD 2306,
PureVisionHD 1080 7611, PureVisionHD 1080 XMAS 2026 7107, LCARS 6961.

## Matrix results (16 selectable skin roots, x64 + x86)

| Skin root | x64 | x86 | Result | Notes |
|---|---|---|---|---|
| Apollo | pass | pass | Basic Home renders | 1952x1148 screenshot |
| Ares | pass | pass | Basic Home renders | 1952x1148 screenshot |
| Avallanche | pass | pass | Basic Home renders | 1952x1148 screenshot |
| Avalon | pass | pass | Basic Home renders | 1952x1148 screenshot |
| Backdrop | pass | pass | Basic Home renders | 1952x1148 screenshot |
| DefaultWideHD | pass | pass | Basic Home renders | stock 1.39 skin |
| mustayaluca | pass | pass | Basic Home renders | 1952x1148 screenshot |
| StreamedMP | pass | pass | Basic Home renders | 1952x1148 screenshot |
| Titan | pass | pass | Basic Home renders | stock 1.39 skin |
| Xtreme | pass | pass | Basic Home renders | 1952x1148 screenshot |
| aMPed | pass | pass | Basic Home renders | theme aMPed; 11/12 log errors incl. 3 extra GUIListControl PreAllocResources NREs; raw #WorldWeather placeholders since WorldWeather is unconfigured |
| TITANIUS | pass | pass | Basic Home renders | theme Skin default; 9/9 log errors (baseline/non-fatal); raw #WorldWeather/#WorldNews placeholders |
| MayaHD | partial | partial | Basic Home renders empty | known limitation: only background, MENU tab, `#SleepControl.Counter`; no tiles (plugin/data dependencies of the tiles). Classic Home (`startbasichome=no`) also checked: background/MENU tab only; screenshots `x64-MayaHD-Home.png`/`x86-MayaHD-Home.png` |
| PureVisionHD 1080 | partial | partial | Basic Home renders empty | pure skin background/theme renders (Brave New World), but no Basic Home tiles/menu; red unresolved `#SleepControl...` text; no missing-texture placeholder; no error dialog. Likely requires BasicHome Editor/menu data provisioning |
| PureVisionHD 1080 XMAS 2026 | partial | partial | Basic Home renders empty | Xmas background/frame/clock renders, but no Basic Home tiles/menu; red unresolved `#SleepControl...` text; no missing-texture placeholder; no error dialog |
| LCARS | pass | pass | Basic Home renders | LCARS frame + menu list (TV Guide, Recorded TV, Scheduled, Search, Clickfinder) and status blocks; unresolved `#SleepControl...`/`#ClickfinderPG...` placeholders because those plugins are unconfigured; no missing texture |

The 13 roots marked pass render a usable Basic Home on x64 and x86. The three
partial roots (MayaHD, PureVisionHD 1080, PureVisionHD 1080 XMAS 2026) render
their skin background/frame without error dialogs or missing-texture boxes but
have no Basic Home tiles/menu on a fresh clean client. Screenshots are in this
directory (x64 and x86, 1952x1148; 32 matrix screenshots plus 2 MayaHD
classic-Home screenshots).

Log error counts: x64 8-14 typical for the standard roots, aMPed 11, TITANIUS 9,
MayaHD 9, PureVisionHD 9/9, LCARS 9; x86 9-15 typical, aMPed 12, TITANIUS 9,
MayaHD 10, PureVisionHD 10/10, LCARS 10 (baseline/optional notices, HID
repeats on Xtreme x86, plus aMPed GUIListControl warnings; no fatal startup
errors). P3 and P4 package audit remains 98 pass, 0 blocked.
