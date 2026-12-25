# Window plugin x skin matrix (skin-owned layouts)

Generated 2026-12-25 from the 100 plugin manifests (window plugins) and `audit/p4/roots.txt`.

- Coverage source: **skin packages / skin sources**. All 56 plugin packages removed their `%Skin%` entries; the maintained skins own the plugin layouts and media (migration log: `C:\OpenCode\mp-tools\skin_migration\README.md`).
- Window plugins: **56** (manifests with `window_ids`; process-only packages excluded).
- Selectable skin roots: **26**: 22 maintained skins (20 packaged + source-owned Titan/DefaultWideHD) and 4 Catavolt skins listed as ignored (not touched, not claimed).
- Required control IDs are the canonical control IDs of each plugin's window id, frozen from the plugin packages' own skin XMLs before the `%Skin%` cleanup (`audit/skin_plugin_contract.json`, matrix of 2026-12-23), next to the skin layout file names each plugin loads. This is a static contract and includes decorative/secondary ids from the canonical layouts; the P4 window sweeps after the migration reported 0 missing bound controls and 0 skin errors on the maintained skins (runtime warnings remain authoritative, see `C:\OpenCode\mp-tools\skin_migration\README.md`).
- `skin_plugin_matrix.json` has the full per-plugin/per-skin contract; `skin_plugin_matrix.csv` is the flat table.

## Skin coverage (maintained skins)

| Skin | Resolution | Plugins with skin layouts | of 56 | Skins with all window ids | Missing controls (covered) | Uncovered plugins |
|---|---|---:|---:|---:|---:|---:|
| aMPed | 1920x1080 | 51 | 56 | 51 | 18 | 5 |
| Apollo | 1920x1080 | 49 | 56 | 49 | 9 | 7 |
| Ares | 1920x1080 | 49 | 56 | 49 | 11 | 7 |
| Athena | 1920x1080 | 49 | 56 | 49 | 7 | 7 |
| Avallanche | 1920x1080 | 51 | 56 | 51 | 13 | 5 |
| Avalon | 1920x1080 | 51 | 56 | 51 | 13 | 5 |
| Backdrop | 1920x1080 | 50 | 56 | 50 | 16 | 6 |
| Black & White 1080 | 1920x1080 | 49 | 56 | 49 | 6 | 7 |
| Black Glass | 1280x720 | 51 | 56 | 51 | 25 | 5 |
| CLR | 1280x720 | 50 | 56 | 50 | 15 | 6 |
| DefaultWideHD | 1920x1080 | 50 | 56 | 50 | 24 | 6 |
| Fidelity 1.4 | 1280x720 | 51 | 56 | 51 | 5 | 5 |
| Frames | 1280x720 | 51 | 56 | 51 | 11 | 5 |
| Maya | 1366x768 | 51 | 56 | 51 | 14 | 5 |
| MayaHD | 1920x1080 | 51 | 56 | 51 | 11 | 5 |
| mustayaluca | 1920x1080 | 52 | 56 | 52 | 12 | 4 |
| Reflex | 1920x1080 | 49 | 56 | 49 | 10 | 7 |
| StreamedMP | 1920x1080 | 51 | 56 | 51 | 19 | 5 |
| Titan | 1920x1080 | 49 | 56 | 49 | 4 | 7 |
| Xface | 1366x768 | 51 | 56 | 51 | 6 | 5 |
| XFactor | 1280x720 | 50 | 56 | 50 | 15 | 6 |
| Xtreme | 1920x1080 | 52 | 56 | 52 | 13 | 4 |

## Ignored (Catavolt) skins

| Skin | Resolution | Status |
|---|---|---|
| LCARS | 1920x1080 | ignored - Catavolt skin, files/packages not touched, not claimed |
| PureVisionHD 1080 XMAS 2026 | 1920x1080 | ignored - Catavolt skin, files/packages not touched, not claimed |
| PureVisionHD 1080 | 1920x1080 | ignored - Catavolt skin, files/packages not touched, not claimed |
| TITANIUS | 1920x1080 | ignored - Catavolt skin, files/packages not touched, not claimed |

## Window plugins

| Plugin | Window IDs | Canonical control IDs | Maintained skins with window XML | Missing controls skins |
|---|---|---|---:|---:|
| APODPlugin | 3355 | 3355:[0,2,3,4,5,6] | 22/22 | 1 |
| Avalon | 16002 | 16002:[1,2,3,4,5,6,8] | 12/22 | 2 |
| AxisCameras | 9548 | 9548:[0,1,50,60] | 22/22 | 0 |
| BingImage | 3356 | 3356:[0,3,4,5,6,7] | 22/22 | 1 |
| ClickfinderProgramGuide | 165654465 | 165654465:[] | 22/22 | 0 |
| Connect4 | 22031969 | 22031969:[1,2,3,4,5,6,15,18,101,102,103,104,105,106,107,111,112,113,114,115,116,117,121,122,123,124,125,126,127,131,132,133,134,135,136,137,141,142,143,144,145,146,147,151,152,153,154,155,156,157,201,202,203,301,302,303,304,305,306,307] | 22/22 | 6 |
| DownloadCentral | 181966 | 181966:[0,101,102,103] | 22/22 | 0 |
| FileExplorer | 557311 | 557311:[0,1,2,3,4,9,10,11,37483] | 22/22 | 21 |
| FritzBox | 464554871 | 464554871:[0,1,2,3,4,9,500,4711,66670] | 22/22 | 11 |
| Frustration | 32647501 | 32647501:[1,2,3,5,10,11,12,13,14,201,202,203,500,501,502,503,504,505,506,507,508,509,510,511,512,513,514,515,516,517,518,519,520,521,522,523,524,525,526,527,528,529,530,531,532,533,534,535,536,537,538,539,600,601,602,603,610,611,612,613,620,621,622,623,630,631,632,633,700,701,702,703,710,711,712,713,720,721,722,723,730,731,732,733,800] | 22/22 | 6 |
| GUIWikipedia | 4711 | 4711:[0,1,4,5,10,11,12,13,14,20,25] | 22/22 | 16 |
| HebrewSubtitleDownloader | 34171 | - | 0/22 | 0 |
| HTPCInfo | 7972 | 7972:[0,3,4,5,6,7,50] | 22/22 | 3 |
| IMDbPlus | 31415 | 31415:[0,1,2,3,4,13,50,500,96742,99998,99999] | 22/22 | 4 |
| MailTip | 7970 | 7970:[0,2,3,4,5,6,7,9,50] | 22/22 | 4 |
| MediaTip | 7980 | 7980:[0,2,3,4,5,7] | 22/22 | 6 |
| MovingPictures | 96742 | 96742:[0,1,11,18] | 22/22 | 8 |
| mp-transmission | 56345 | 56345:[0,1,5] | 22/22 | 0 |
| MP-TVSeries | 9811 | 9811:[0,1,51,524,525] | 22/22 | 17 |
| MPEIPlugin | 801 | 801:[0,1,2,3,5,6,8,9,10,11] | 22/22 | 4 |
| mpNZB | 3847 | 3847:[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,50,52] | 22/22 | 11 |
| MultiShortcut | 26001 | - | 0/22 | 0 |
| MusicInfoHandler | 1599 | 1599:[0,1,500] | 22/22 | 4 |
| Mustayaluca | 16002 | 16002:[1,2,3,4,5,6,8] | 12/22 | 2 |
| mvCentral | 112011 | 112011:[0,1,2,3,5,6,7,8,9,10,11,12,13,50,55555,258456951,258456952] | 22/22 | 14 |
| MyAlarm | 50900 | 50900:[0,2,4,50,61,62,63,64] | 22/22 | 3 |
| MyEmulators | 50910 | 50910:[9,10,11,12,13,40,50,101,102,103,104,105,106,107,108,109,110,999] | 22/22 | 10 |
| MyFilms | 7986 | 7986:[0,1,2,3,4,5,6,7,8,11,12,21,22,34,35,36,37,38,39,40,41,50,1020,1021,1022,1025,1027,2001,2002,2003,2012,2073,2080,3004,10011,10012,10013,10014] | 22/22 | 14 |
| MyHexxagon | 1234711 | 1234711:[1,2,3,4,5,6,8,9,10,12,13,14,15,22,23,24,25,26,32,33,34,35,36,37,42,43,44,45,46,47,48,52,53,54,55,56,57,58,59,62,63,64,65,66,67,68,69,70,73,74,75,76,77,78,79,80,84,85,86,87,88,89,90,95,96,97,98,99,100,106,107,108,109,110,202,203] | 22/22 | 6 |
| MyLyrics | 90478 | 90478:[0,2,11,20,21,24,25,26,27,30,32,33,50,112,117,118,121,123,200,201,202,203,204,205,206,207,208,209,210,211,212,300,301,302,303,304,305,306,307,308,309,310,311,312,400,401,402,403,404,405,406,407,408,409,410,411,412,500,501,502,503,504,505,506,507,508,509,510,511,512,600,601,602,603,604,605,606,607,608,609,610,611,612,901,1011,1020,1021,1337,1956,1957,1958,1959] | 22/22 | 19 |
| MyMenu | 5678 | - | 0/22 | 0 |
| MyMPlayer | 9533 | 9533:[1,2,3,5,6,7,50,201] | 22/22 | 0 |
| MyPipes | 426144 | 426144:[0,1,2,4,6,8,10,25,28,31,201,202,203,204,205,206,207,208] | 22/22 | 2 |
| MyPrograms | 3 | 3:[0,1,2,4,5,6] | 22/22 | 6 |
| MySports | 87352 | 87352:[0,1,18,19,20,21,22,50] | 22/22 | 2 |
| MyTorrents | 15980 | - | 0/22 | 0 |
| MyVideoImporter | 99555 | 99555:[0,1025] | 22/22 | 0 |
| PowerControl | 3361 | 3361:[0,3,4,5] | 22/22 | 1 |
| RadioTime | 25650 | 25650:[1,2,3,4,5,6,7,8,9,10,11,47,51,81] | 22/22 | 12 |
| ScreenControl | 3359 | 3359:[0,3,4,5] | 22/22 | 0 |
| ShowTimes | 7111992 | 7111992:[0,2,3,4,23,24,34,40,41,42,43,46,50,51,52,53,54,55,56,57,58,59] | 22/22 | 0 |
| SleepControl | 3360 | 3360:[0,3,4,5] | 22/22 | 0 |
| SubCentral | 84623 | 84623:[0,101,102,103,202,203,204,205,206] | 22/22 | 3 |
| Trakt | 87258 | 87258:[0,9,10,11,12,13,14,15,17,101,202,300,301] | 22/22 | 13 |
| Translator | 4756 | 4756:[1,50,47561,47562,47563,47564,47565] | 22/22 | 0 |
| TVWishList | 70943675 | 70943675:[1,2,3,4,5,6,7,8,9,10,20,21,22,51,61,70] | 22/22 | 5 |
| VeraControl | 1972 | 1972:[0,1,2,3,10,20,30,31,32,33,40,41,50,500,501,502,503,504,505,506] | 22/22 | 0 |
| VoiceMemo | 3363 | 3363:[0,3,4,5] | 22/22 | 0 |
| VolumeControl | 3362 | 3362:[0,4,5,6,7] | 22/22 | 0 |
| WiFiManager | 4855 | 4855:[1,2,3,50,201] | 22/22 | 1 |
| WorldClock | 7978 | 7978:[0,4,5,6,50,100,101,102,103,104,105,106] | 22/22 | 8 |
| WorldNews | 7979 | 7979:[0,2,3,4,5,6,7,9,50] | 22/22 | 5 |
| WorldPlaces | 7981 | 7981:[0,2,3,4,5,6,7,9,50] | 22/22 | 1 |
| WorldWeather | 7977 | 7977:[0,2,3,4,5,9,10,11,12,13,14,15,5050] | 22/22 | 15 |
| Xtreme | 7982 | 7982:[0,1,2,3] | 6/22 | 4 |
| Yahtzee | 22031923 | 22031923:[1,2,3,4,5,6,7,8,201,202,203,501,502,503,504,505,506,507,508,509,510,511,512,513,514,515,516,601,602,603,604,605,606,607,608,609,610,611,612,613,614,615,616,621,622,623,624,625,626,627,628,629,630,631,632,633,634,635,636,641,642,643,644,645,646,647,648,649,650,651,652,653,654,655,656,661,662,663,664,665,666,667,668,669,670,671,672,673,674,675,676,801,802,803,804,805,901,902,903,904,905] | 22/22 | 6 |

## Notes

- A missing skin row means the maintained skin carries no layout file with the name the plugin loads; the plugin package installs no skin files any more.
- Theme copies with the same window id are included; the runtime sweep loads the active theme and remains authoritative for per-theme checks.
- Catavolt's skins (LCARS, PureVisionHD 1080, PureVisionHD 1080 XMAS 2026, TITANIUS) are excluded from all coverage claims.
- HebrewSubtitleDownloader, MultiShortcut and MyMenu expose no skin window; MyTorrents uses its plugin-local universal `MyTorrents.Skin` layouts; the SkinInfo window (`xtreme` row) ships its SkinInfo.xml/MySkinInfo.xml as cross-skin files from the Xtreme skin package. Those four rows are not per-skin layouts of the maintained skins.
- Plugin packages ship 0 `%Skin%` entries (all 56 cleaned and released in the 25 December 2026 migration; WorldPlaces 2.1.22 clean); the skin packages own their plugin layouts and media.
