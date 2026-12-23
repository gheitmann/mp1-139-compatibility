# P4 plugin-window runtime matrix - full x64 run

Generated from `audit/p4-windows/x64-*.json` (26 selectable skins x 56 window plugins). Each skin sweep opens the client once and activates every plugin's first window id through the `WindowSweep` process plugin; the client is restarted automatically after a plugin leaves it hung. A case counts as opened only when the expected window init token is present in the client log.


## Summary

| Case count | Opened with expected window | Not opened / wrong window | Cases with missing controls | Cases with skin errors |
|---|---:|---:|---:|---:|
| 1456 | 1404 | 52 | 179 | 2 |

## Per skin

| Skin | Resolution | Opened | Missing controls | Skin errors |
|---|---|---:|---:|---:|
| aMPed | 1920x1080 | 54/56 | 9 | 0 |
| Apollo | 1920x1080 | 54/56 | 4 | 0 |
| Ares | 1920x1080 | 54/56 | 5 | 0 |
| Athena | 1920x1080 | 54/56 | 4 | 0 |
| Avallanche | 1920x1080 | 54/56 | 7 | 0 |
| Avalon | 1920x1080 | 54/56 | 7 | 1 |
| Backdrop | 1920x1080 | 54/56 | 5 | 0 |
| Black & White 1080 | 1920x1080 | 54/56 | 3 | 0 |
| Black Glass | 1280x720 | 54/56 | 12 | 0 |
| CLR | 1280x720 | 54/56 | 6 | 0 |
| DefaultWideHD | 1920x1080 | 54/56 | 10 | 0 |
| Fidelity 1.4 | 1280x720 | 54/56 | 5 | 0 |
| Frames | 1280x720 | 54/56 | 9 | 0 |
| LCARS | 1920x1080 | 54/56 | 11 | 0 |
| Maya | 1366x768 | 54/56 | 12 | 0 |
| MayaHD | 1920x1080 | 54/56 | 8 | 0 |
| mustayaluca | 1920x1080 | 54/56 | 5 | 0 |
| PureVisionHD 1080 | 1920x1080 | 54/56 | 7 | 0 |
| PureVisionHD 1080 XMAS 2026 | 1920x1080 | 54/56 | 11 | 0 |
| Reflex | 1920x1080 | 54/56 | 6 | 0 |
| StreamedMP | 1920x1080 | 54/56 | 7 | 0 |
| Titan | 1920x1080 | 54/56 | 5 | 1 |
| TITANIUS | 1920x1080 | 54/56 | 6 | 0 |
| Xface | 1366x768 | 54/56 | 4 | 0 |
| XFactor | 1280x720 | 54/56 | 6 | 0 |
| Xtreme | 1920x1080 | 54/56 | 5 | 0 |

## Per plugin

| Plugin | Window IDs | Opened | Missing controls | Skin errors |
|---|---|---:|---:|---:|
| APODPlugin | 3355 | 26/26 | 4 | 0 |
| Avalon | 16002 | 26/26 | 3 | 0 |
| AxisCameras | 9548 | 26/26 | 0 | 0 |
| BingImage | 3356 | 26/26 | 5 | 0 |
| ClickfinderProgramGuide | 165654465 | 26/26 | 0 | 0 |
| Connect4 | 22031969 | 26/26 | 0 | 0 |
| DownloadCentral | 181966 | 26/26 | 0 | 0 |
| FileExplorer | 557311 | 26/26 | 0 | 0 |
| FritzBox | 464554871 | 26/26 | 11 | 0 |
| Frustration | 32647501 | 26/26 | 0 | 0 |
| GUIWikipedia | 4711 | 26/26 | 1 | 0 |
| HebrewSubtitleDownloader | 34171 | 26/26 | 0 | 0 |
| HTPCInfo | 7972 | 26/26 | 0 | 0 |
| IMDbPlus | 31415 | 26/26 | 0 | 0 |
| MailTip | 7970 | 26/26 | 1 | 0 |
| MediaTip | 7980 | 26/26 | 0 | 0 |
| MovingPictures | 96742 | 26/26 | 26 | 0 |
| mp-transmission | 56345 | 26/26 | 0 | 0 |
| MP-TVSeries | 9811 | 26/26 | 26 | 0 |
| MPEIPlugin | 801 | 26/26 | 21 | 0 |
| mpNZB | 3847 | 26/26 | 1 | 0 |
| MultiShortcut | 26001 | 26/26 | 0 | 0 |
| MusicInfoHandler | 1599 | 26/26 | 0 | 0 |
| Mustayaluca | 16002 | 26/26 | 4 | 0 |
| mvCentral | 112011 | 26/26 | 7 | 1 |
| MyAlarm | 50900 | 26/26 | 0 | 0 |
| MyEmulators | 50910 | 26/26 | 9 | 0 |
| MyFilms | 7986 | 26/26 | 0 | 0 |
| MyHexxagon | 1234711 | 26/26 | 0 | 0 |
| MyLyrics | 90478 | 26/26 | 0 | 0 |
| MyMenu | 5678 | 0/26 | 0 | 0 |
| MyMPlayer | 9533 | 26/26 | 0 | 0 |
| MyPipes | 426144 | 26/26 | 0 | 0 |
| MyPrograms | 3 | 26/26 | 17 | 0 |
| MySports | 87352 | 26/26 | 1 | 0 |
| MyTorrents | 5678 | 0/26 | 0 | 0 |
| MyVideoImporter | 99555 | 26/26 | 0 | 0 |
| PowerControl | 3361 | 26/26 | 7 | 1 |
| RadioTime | 25650 | 26/26 | 0 | 0 |
| ScreenControl | 3359 | 26/26 | 1 | 0 |
| ShowTimes | 7111992 | 26/26 | 20 | 0 |
| SleepControl | 3360 | 26/26 | 0 | 0 |
| SubCentral | 84623 | 26/26 | 1 | 0 |
| Trakt | 87258 | 26/26 | 0 | 0 |
| Translator | 4756 | 26/26 | 0 | 0 |
| TVWishList | 70943675 | 26/26 | 0 | 0 |
| VeraControl | 1972 | 26/26 | 0 | 0 |
| VoiceMemo | 3363 | 26/26 | 0 | 0 |
| VolumeControl | 3362 | 26/26 | 2 | 0 |
| WiFiManager | 4855 | 26/26 | 0 | 0 |
| WorldClock | 7978 | 26/26 | 11 | 0 |
| WorldNews | 7979 | 26/26 | 0 | 0 |
| WorldPlaces | 7981 | 26/26 | 0 | 0 |
| WorldWeather | 7977 | 26/26 | 0 | 0 |
| Xtreme | 7982 | 26/26 | 0 | 0 |
| Yahtzee | 22031923 | 26/26 | 0 | 0 |

## Findings: cases not opened

| Skin | Plugin | Window IDs | Token matched | Observed window init |
|---|---|---|---|---|
| aMPed | MyMenu | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| aMPed | MyTorrents | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| Apollo | MyMenu | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| Apollo | MyTorrents | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| Ares | MyMenu | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| Ares | MyTorrents | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| Athena | MyMenu | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| Athena | MyTorrents | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| Avallanche | MyMenu | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| Avallanche | MyTorrents | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| Avalon | MyMenu | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| Avalon | MyTorrents | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| Backdrop | MyMenu | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| Backdrop | MyTorrents | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| Black & White 1080 | MyMenu | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| Black & White 1080 | MyTorrents | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| Black Glass | MyMenu | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| Black Glass | MyTorrents | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| CLR | MyMenu | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| CLR | MyTorrents | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| DefaultWideHD | MyMenu | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| DefaultWideHD | MyTorrents | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| Fidelity 1.4 | MyMenu | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| Fidelity 1.4 | MyTorrents | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| Frames | MyMenu | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| Frames | MyTorrents | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| LCARS | MyMenu | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| LCARS | MyTorrents | 5678 | no | - |
| Maya | MyMenu | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| Maya | MyTorrents | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| MayaHD | MyMenu | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| MayaHD | MyTorrents | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| mustayaluca | MyMenu | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| mustayaluca | MyTorrents | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| PureVisionHD 1080 | MyMenu | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| PureVisionHD 1080 | MyTorrents | 5678 | no | - |
| PureVisionHD 1080 XMAS 2026 | MyMenu | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| PureVisionHD 1080 XMAS 2026 | MyTorrents | 5678 | no | - |
| Reflex | MyMenu | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| Reflex | MyTorrents | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| StreamedMP | MyMenu | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| StreamedMP | MyTorrents | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| Titan | MyMenu | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| Titan | MyTorrents | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| TITANIUS | MyMenu | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| TITANIUS | MyTorrents | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| Xface | MyMenu | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| Xface | MyTorrents | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| XFactor | MyMenu | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| XFactor | MyTorrents | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| Xtreme | MyMenu | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |
| Xtreme | MyTorrents | 5678 | no | Window: CentralizedDatabase.CentralizedDatabase init |

## Findings: missing controls in plugin skin XMLs

| Plugin | File | Control ID | Property | Skins affected |
|---|---|---:|---|---:|
| MP-TVSeries | TVSeries.xml | 526 | loadingImage | 26 |
| MovingPictures | movingpictures.xml | 12 | loadingImage | 26 |
| MovingPictures | movingpictures.xml | 5 | settingsButton | 23 |
| MPEIPlugin | myextensions2.xml | 10 | btnOnlyStable | 21 |
| MPEIPlugin | myextensions2.xml | 11 | btnOnlyCompatible | 21 |
| MovingPictures | movingpictures.xml | 20 | scanNewMoviesButton | 20 |
| ShowTimes | ShowTimesGUI.xml | 51 | headerLabel | 20 |
| ShowTimes | ShowTimesGUI.xml | 52 | detailsText | 20 |
| ShowTimes | ShowTimesGUI.xml | 53 | statusLabel | 20 |
| ShowTimes | ShowTimesGUI.xml | 55 | posterImage | 20 |
| ShowTimes | ShowTimesGUI.xml | 56 | fanartImage | 20 |
| MovingPictures | movingpictures.xml | 7 | textToggleButton | 19 |
| MovingPictures | movingpictures.xml | 19 | searchButton | 15 |
| MP-TVSeries | TVSeries.xml | 10 | filterButton | 13 |
| FritzBox | FritzManager.xml | 4711 | headerLabel | 11 |
| WorldClock | WorldClock.xml | 4 | headerLabel | 11 |
| WorldClock | WorldClock.xml | 5 | footerLabel | 11 |
| WorldClock | WorldClock.xml | 6 | profileLabel | 11 |
| MyPrograms | myprograms.xml | 5 | btnViews | 10 |
| ShowTimes | ShowTimesGUI.xml | 34 | legacyDetailsText | 10 |
| MovingPictures | movingpictures.xml | 2 | cycleViewButton | 9 |
| MyEmulators | myEmulators.xml | 9 | headerText | 9 |
| MovingPictures | movingpictures.xml | 13 | workingAnimation | 8 |
| MovingPictures | movingpictures.xml | 18 | movieStartIndicator | 8 |
| MovingPictures | movingpictures.xml | 16 | parentalControlsIndicator | 7 |
| MyPrograms | myprograms.xml | 3 | btnSortBy | 7 |
| PowerControl | PowerControl.xml | 5 | statusLabel | 7 |
| mvCentral | mvCentral.xml | 12 | MetadataProgressBar | 7 |
| MPEIPlugin | myextensions2.xml | 9 | btnCheckForUpdates | 6 |
| BingImage | BingImage.xml | 5 | infoLabel | 5 |
| BingImage | BingImage.xml | 6 | infoBackground | 5 |
| BingImage | BingImage.xml | 7 | statusLabel | 5 |
| APODPlugin | APODPlugin.xml | 3 | bgimage | 4 |
| Avalon | webbrowser.xml | 2 | btnBack | 3 |
| Avalon | webbrowser.xml | 3 | btnForward | 3 |
| Avalon | webbrowser.xml | 4 | btnRefresh | 3 |
| Avalon | webbrowser.xml | 5 | btnStop | 3 |
| Avalon | webbrowser.xml | 6 | btnHome | 3 |
| Avalon | webbrowser.xml | 8 | btnUrl | 3 |
| MP-TVSeries | TVSeries.xml | 66 | m_Logos_Image | 3 |
| MovingPictures | movingpictures.xml | 17 | filteringIndicator | 3 |
| MovingPictures | movingpictures.xml | 4 | filterButton | 3 |
| Mustayaluca | webbrowser.xml | 2 | btnBack | 3 |
| Mustayaluca | webbrowser.xml | 3 | btnForward | 3 |
| Mustayaluca | webbrowser.xml | 4 | btnRefresh | 3 |
| Mustayaluca | webbrowser.xml | 5 | btnStop | 3 |
| Mustayaluca | webbrowser.xml | 6 | btnHome | 3 |
| Mustayaluca | webbrowser.xml | 8 | btnUrl | 3 |
| MyEmulators | myEmulators.xml | 101 | starimage1 | 3 |
| MyEmulators | myEmulators.xml | 102 | starimage2 | 3 |
| MyEmulators | myEmulators.xml | 103 | starimage3 | 3 |
| MyEmulators | myEmulators.xml | 104 | starimage4 | 3 |
| MyEmulators | myEmulators.xml | 105 | starimage5 | 3 |
| MyEmulators | myEmulators.xml | 106 | starimage6 | 3 |
| MyEmulators | myEmulators.xml | 107 | starimage7 | 3 |
| MyEmulators | myEmulators.xml | 108 | starimage8 | 3 |
| MyEmulators | myEmulators.xml | 109 | starimage9 | 3 |
| MyEmulators | myEmulators.xml | 110 | starimage10 | 3 |
| ShowTimes | ShowTimesGUI.xml | 4 | nextButton | 3 |
| MP-TVSeries | TVSeries.xml | 67 | m_Episode_Image | 2 |
| Mustayaluca | dialogOK.xml | 11 | btnYes | 2 |
| MyPrograms | myprograms.xml | 50 | facadeLayout | 2 |
| PowerControl | PowerControl.xml | 4 | headerLabel | 2 |
| VolumeControl | VolumeControl.xml | 6 | barLabel | 2 |
| VolumeControl | VolumeControl.xml | 7 | statusLabel | 2 |
| mvCentral | mvCentral.xml | 11 | BtnSearch | 2 |
| APODPlugin | APODPlugin.xml | 0 | infobgimage | 1 |
| GUIWikipedia | wikipedia.xml | 4 | searchtermLabel | 1 |
| GUIWikipedia | wikipedia.xml | 5 | imagedescLabel | 1 |
| MP-TVSeries | TVSeries.xml | 4 | OptionsMenuButton | 1 |
| MP-TVSeries | TVSeries.xml | 51 | m_ImportAnimation | 1 |
| MP-TVSeries | TVSeries.xml | 524 | FanartBackground | 1 |
| MP-TVSeries | TVSeries.xml | 525 | FanartBackground2 | 1 |
| MailTip | MailTip.xml | 50 | messageList | 1 |
| MovingPictures | movingpictures.xml | 11 | movieBackdropControl2 | 1 |
| MovingPictures | movingpictures.xml | 14 | sortMenuButton | 1 |
| MovingPictures | movingpictures.xml | 15 | toggleParentalControlsButton | 1 |
| MovingPictures | movingpictures.xml | 51 | categoriesFacade | 1 |
| MyEmulators | myEmulators.xml | 40 | text_description | 1 |
| MySports | MySports.xml | 18 | ViewsButton | 1 |
| ScreenControl | ScreenControl.xml | 3 | modeList | 1 |
| ScreenControl | ScreenControl.xml | 4 | headerLabel | 1 |
| SubCentral | SubCentral.xml | 226 | modifySearchAbsoluteNumberingButton | 1 |
| mpNZB | mpNZB.xml | 6 | btnPause | 1 |

## Findings: skin errors

| Skin | Plugin | Error |
|---|---|---|
| Avalon | mvCentral | [2026-12-23 02:03:22,894] [Error  ] [MPMain   ] [ERROR] - SKIN: Missing C:\OpenCode\audit-full-x64\data\skin\Avalon\common.fanart.MvCentral.xml |
| Avalon | mvCentral | [2026-12-23 02:03:22,922] [Error  ] [MPMain   ] [ERROR] - SKIN: Missing C:\OpenCode\audit-full-x64\data\skin\Avalon\common.fanart.MvCentral.xml |
| Titan | PowerControl | [2026-12-23 02:38:34,163] [Error  ] [MPMain   ] [ERROR] - SKIN: Missing C:\OpenCode\audit-full-x64\data\skin\Titan\common.overlays.xml |
| Titan | PowerControl | [2026-12-23 02:38:34,175] [Error  ] [MPMain   ] [ERROR] - SKIN: Missing C:\OpenCode\audit-full-x64\data\skin\Titan\common.overlays.xml |

## Notes

- A case is `opened` only when the expected `window_log_token` for the plugin appears after its window id is activated.

- Duplicate window ids in manifests: `MyMenu` and `MyTorrents` both declare 5678; the P4 client routes 5678 to `CentralizedDatabase.CentralizedDatabase` in this environment, so both are reported as not opened rather than falsely passing. `Avalon` and `Mustayaluca` both declare 16002 and log `MPWebBrowser.GUIWebBrowser`; this is a manifest/skin overlap to review.

- Missing controls are runtime `GUIWindow:OnWindowLoaded ... is missing control id` warnings whose file belongs to the plugin's own skin XML; they are skin-contract findings, not necessarily hard failures.

- Log errors unrelated to the opened plugin remain in the per-case JSON (`log_errors`); this report does not treat unrelated process-plugin startup noise as a case failure.

