# P4 full-install / skin matrix

Date: 2026-12-20 11:40

Full clients audit-full-x64 and audit-full-x86 contain all 98 P3-pass packages
(0 install errors each) plus six extra 1.39 skins:

- Ported/extra skin packages: aMPed 4.1.0, TITANIUS 1.8.0.0, MayaHD 1.8.0.1
- Official upstream packages (tested as published, not forked):
  - PureVisionHD 1080 12.6 (SHA-256 `921f63803ddef05bc34db0794ae5333a0bd42667fd681bd7efe6450866dcfcde`)
  - PureVisionHD 1080 Xmas 2026 (SHA-256 `5e2b05fa570f773be19ef06f17f51651619894ef67d4030cafb12a2dc0119bd5`)
  - LCARS 11.5 (SHA-256 `3b7d6f94bcfffee0a90cc82a09231c7226ba283400bc155d510e57302f592cf3`)

## Matrix results (16 selectable skin roots, x64 + x86: 16 pass)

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
| aMPed | pass | pass | Basic Home renders | theme aMPed; 11/12 log errors incl. GUIListControl PreAllocResources NREs; raw #WorldWeather placeholders since WorldWeather is unconfigured |
| TITANIUS | pass | pass | Basic Home renders | theme Skin default; 9/9 log errors; raw #WorldWeather/#WorldNews placeholders |
| MayaHD | pass | pass | Basic Home renders | **1.8.0.1**: static Basic Home menu (My TV, Videos, Music, Pictures, Plugins, Settings, Radio) plus clock/date; classic Home menu also fixed; no raw placeholders; 9/10 log errors |
| PureVisionHD 1080 | pass | pass | Basic Home renders | official 12.6; requires BasicHome layout `Horizontal (scroll)` in `SkinSettings.xml` (package default `Horizon` leaves Basic Home empty on MP 1.39). SkinSetting configured in both full clients; tiles render (Root Menu, Games, Settings, TV, Videos, Music, Pictures); 9/10 log errors; unresolved SleepControl/ClickfinderPG labels because those plugins are not configured |
| PureVisionHD 1080 XMAS 2026 | pass | pass | Basic Home renders | official 12.6; same `Horizontal (scroll)` setting; Xmas gift-box tiles render (Games, Settings, TV, Videos, Music, Pictures, Weather); raw SleepControl line because plugin is not configured |
| LCARS | pass | pass | Basic Home renders | official 11.5; LCARS frame/menu (TV Guide, Recorded TV, Scheduled, Search, Clickfinder); unresolved #SleepControl/#ClickfinderPG placeholders; no fork |

All 16 selectable roots render a usable Basic Home on x64 and x86 in the full
clients. Screenshots are in this directory (x64 and x86, 1952x1148; 32 matrix
screenshots plus 2 MayaHD classic-Home screenshots). P3 and P4 package audit
remains 98 pass, 0 blocked.

Log error counts: x64 8-14 typical, aMPed 11, TITANIUS 9, MayaHD 9,
PureVisionHD 9/9, LCARS 9; x86 9-15 typical, aMPed 12, TITANIUS 9, MayaHD 10,
PureVisionHD 10/10, LCARS 10 (baseline/optional notices, HID repeats on Xtreme
x86, plus aMPed GUIListControl warnings; no fatal startup errors).
