# P4 full-install / skin matrix

Date: 2026-12-20 03:05

Full clients audit-full-x64 and audit-full-x86 contain all 98 P3-pass packages
(0 install errors each) plus the three extra 1.39 skin packages added to this
matrix: aMPed 4.1.0, TITANIUS 1.8.0.0 and MayaHD 1.8.0.0.0
(`extras: aMPed-4.1.0.0-MP139-1080.mpe1, TITANIUS-1.8.0.0-MP139.mpe1,
MayaHD-1.8.0.0-MP139.mpe1`; x64/x86 installed 2630/2592/2306 files).

## Matrix results (13 selectable skin roots, x64 + x86)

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

The 10 standard roots and aMPed/TITANIUS render Basic Home on x64 and x86
(24 screenshots 1952x1148 in this directory). MayaHD is recorded with its
known empty Basic Home limitation; no error dialog or missing-texture
placeholder is shown.

Log error counts: x64 8-14 typical for the standard roots, aMPed 11, TITANIUS 9,
MayaHD 9; x86 9-15 typical, aMPed 12, TITANIUS 9, MayaHD 10 (baseline/optional
notices, HID repeats on Xtreme x86, plus aMPed GUIListControl warnings; no
fatal startup errors). P3 and P4 package audit remains 98 pass, 0 blocked.
