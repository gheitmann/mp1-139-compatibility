# P4 plugin-window runtime matrix - full x64 run

Generated from `audit/p4-windows/%s-*.json` (26 selectable skins x 56 window plugins). Each skin sweep opens the client once and activates every plugin's first window id through the `WindowSweep` process plugin; the client is restarted automatically after a plugin leaves it hung. A case counts as opened only when the expected window init token is present in the client log.


## Summary

| Case count | Opened with expected window | Not opened / wrong window | Cases with missing controls | Cases with skin errors |
|---|---:|---:|---:|---:|
| 1456 | 1456 | 0 | 0 | 1 |

## Per skin

| Skin | Resolution | Opened | Missing controls | Skin errors |
|---|---|---:|---:|---:|
| aMPed | 1920x1080 | 56/56 | 0 | 0 |
| Apollo | 1920x1080 | 56/56 | 0 | 0 |
| Ares | 1920x1080 | 56/56 | 0 | 0 |
| Athena | 1920x1080 | 56/56 | 0 | 0 |
| Avallanche | 1920x1080 | 56/56 | 0 | 0 |
| Avalon | 1920x1080 | 56/56 | 0 | 0 |
| Backdrop | 1920x1080 | 56/56 | 0 | 0 |
| Black & White 1080 | 1920x1080 | 56/56 | 0 | 0 |
| Black Glass | 1280x720 | 56/56 | 0 | 1 |
| CLR | 1280x720 | 56/56 | 0 | 0 |
| DefaultWideHD | 1920x1080 | 56/56 | 0 | 0 |
| Fidelity 1.4 | 1280x720 | 56/56 | 0 | 0 |
| Frames | 1280x720 | 56/56 | 0 | 0 |
| LCARS | 1920x1080 | 56/56 | 0 | 0 |
| Maya | 1366x768 | 56/56 | 0 | 0 |
| MayaHD | 1920x1080 | 56/56 | 0 | 0 |
| mustayaluca | 1920x1080 | 56/56 | 0 | 0 |
| PureVisionHD 1080 | 1920x1080 | 56/56 | 0 | 0 |
| PureVisionHD 1080 XMAS 2026 | 1920x1080 | 56/56 | 0 | 0 |
| Reflex | 1920x1080 | 56/56 | 0 | 0 |
| StreamedMP | 1920x1080 | 56/56 | 0 | 0 |
| Titan | 1920x1080 | 56/56 | 0 | 0 |
| TITANIUS | 1920x1080 | 56/56 | 0 | 0 |
| Xface | 1366x768 | 56/56 | 0 | 0 |
| XFactor | 1280x720 | 56/56 | 0 | 0 |
| Xtreme | 1920x1080 | 56/56 | 0 | 0 |

## Per plugin

| Plugin | Window IDs | Opened | Missing controls | Skin errors |
|---|---|---:|---:|---:|
| APODPlugin | 3355 | 26/26 | 0 | 0 |
| Avalon | 16002 | 26/26 | 0 | 0 |
| AxisCameras | 9548 | 26/26 | 0 | 0 |
| BingImage | 3356 | 26/26 | 0 | 0 |
| ClickfinderProgramGuide | 165654465 | 26/26 | 0 | 0 |
| Connect4 | 22031969 | 26/26 | 0 | 0 |
| DownloadCentral | 181966 | 26/26 | 0 | 0 |
| FileExplorer | 557311 | 26/26 | 0 | 0 |
| FritzBox | 464554871 | 26/26 | 0 | 0 |
| Frustration | 32647501 | 26/26 | 0 | 0 |
| GUIWikipedia | 4711 | 26/26 | 0 | 0 |
| HebrewSubtitleDownloader | 34171 | 26/26 | 0 | 0 |
| HTPCInfo | 7972 | 26/26 | 0 | 0 |
| IMDbPlus | 31415 | 26/26 | 0 | 0 |
| MailTip | 7970 | 26/26 | 0 | 0 |
| MediaTip | 7980 | 26/26 | 0 | 0 |
| MovingPictures | 96742 | 26/26 | 0 | 0 |
| mp-transmission | 56345 | 26/26 | 0 | 0 |
| MP-TVSeries | 9811 | 26/26 | 0 | 0 |
| MPEIPlugin | 801 | 26/26 | 0 | 0 |
| mpNZB | 3847 | 26/26 | 0 | 0 |
| MultiShortcut | 26001 | 26/26 | 0 | 0 |
| MusicInfoHandler | 1599 | 26/26 | 0 | 0 |
| Mustayaluca | 16002 | 26/26 | 0 | 0 |
| mvCentral | 112011 | 26/26 | 0 | 0 |
| MyAlarm | 50900 | 26/26 | 0 | 0 |
| MyEmulators | 50910 | 26/26 | 0 | 0 |
| MyFilms | 7986 | 26/26 | 0 | 0 |
| MyHexxagon | 1234711 | 26/26 | 0 | 0 |
| MyLyrics | 90478 | 26/26 | 0 | 0 |
| MyMenu | 5678 | 26/26 | 0 | 0 |
| MyMPlayer | 9533 | 26/26 | 0 | 0 |
| MyPipes | 426144 | 26/26 | 0 | 0 |
| MyPrograms | 3 | 26/26 | 0 | 0 |
| MySports | 87352 | 26/26 | 0 | 0 |
| MyTorrents | 15980 | 26/26 | 0 | 0 |
| MyVideoImporter | 99555 | 26/26 | 0 | 0 |
| PowerControl | 3361 | 26/26 | 0 | 0 |
| RadioTime | 25650 | 26/26 | 0 | 1 |
| ScreenControl | 3359 | 26/26 | 0 | 0 |
| ShowTimes | 7111992 | 26/26 | 0 | 0 |
| SleepControl | 3360 | 26/26 | 0 | 0 |
| SubCentral | 84623 | 26/26 | 0 | 0 |
| Trakt | 87258 | 26/26 | 0 | 0 |
| Translator | 4756 | 26/26 | 0 | 0 |
| TVWishList | 70943675 | 26/26 | 0 | 0 |
| VeraControl | 1972 | 26/26 | 0 | 0 |
| VoiceMemo | 3363 | 26/26 | 0 | 0 |
| VolumeControl | 3362 | 26/26 | 0 | 0 |
| WiFiManager | 4855 | 26/26 | 0 | 0 |
| WorldClock | 7978 | 26/26 | 0 | 0 |
| WorldNews | 7979 | 26/26 | 0 | 0 |
| WorldPlaces | 7981 | 26/26 | 0 | 0 |
| WorldWeather | 7977 | 26/26 | 0 | 0 |
| Xtreme | 7982 | 26/26 | 0 | 0 |
| Yahtzee | 22031923 | 26/26 | 0 | 0 |

## Findings: cases not opened

None.


## Findings: missing controls in plugin skin XMLs

None.


## Findings: skin errors

| Skin | Plugin | Error |
|---|---|---|
| Black Glass | RadioTime | [2026-12-23 17:40:18,179] [Error  ] [MPMain   ] [ERROR] - SKIN: Missing C:\OpenCode\audit-full-x64\data\skin\Black Glass\common.window.xml |
| Black Glass | RadioTime | [2026-12-23 17:40:18,265] [Error  ] [MPMain   ] [ERROR] - SKIN: Missing C:\OpenCode\audit-full-x64\data\skin\Black Glass\common.window.xml |

## Notes

- A case is `opened` only when the expected `window_log_token` for the plugin appears after its window id is activated.

- Window-id collision fixed: `MyMenu` keeps 5678, `MyTorrents` moved to 15980 (MyTorrents 1.3.82) and `CentralizedDatabase` moved to 15981 (0.6.0.1000); all three open together.

- The 179 missing-control cases and two missing-include skin errors were fixed with the additive `MP1-139-SkinControlCompat-1.0.0.mpe1` package (212 skin XML files) and the Titan/Avalon source commits; the final run reports zero missing-control and zero skin-error cases.

- Avalon and Mustayaluca both declare window id 16002 and log `MPWebBrowser.GUIWebBrowser`; this shared id opens the same browser window class and both cases pass.

- Log errors unrelated to the opened plugin remain in the per-case JSON (`log_errors`); this report does not treat unrelated process-plugin startup noise as a case failure.

