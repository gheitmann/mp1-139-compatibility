# Audit report — MediaPortal 1.39 ports

Generated from `audit/manifests/*.json`, `audit/runs/*.json`, `audit/collisions.json`.

## Status counts
| Stage | pass | fail | pending | n/a |
|---|---:|---:|---:|---:|
| P0 | 79 | 0 | 0 | 0 |
| P1 | 75 | 0 | 0 | 4 |
| P2 | 41 | 0 | 0 | 35 |
| P3 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 |

Packages: **97**  
Collision report: 76 shared destinations, 24 cross-package content conflicts, 46 identical duplicates (`audit/collisions.md`).

## Package matrix
| Package | Kind | Process DLLs | Window DLLs | P0 | P1 | P2 | P3 | P4 |
|---|---|---:|---:|---|---|---|---|---|
| AndroidRemote | mpe1 | 1 | 0 | pass | pass | n/a | blocked | blocked |
| APODPlugin | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| Apollo | mpe1 | 1 | 0 | pass | pass | n/a | blocked | blocked |
| Ares | mpe1 | 1 | 0 | pass | pass | n/a | blocked | blocked |
| AtmoLight | mpe1 | 3 | 0 | pass | pass | n/a | blocked | blocked |
| AudioSwitcher | mpe1 | 0 | 3 | pass | pass | blocked | blocked | blocked |
| Avallanche | mpe1 | 1 | 0 | blocked | blocked | blocked | blocked | blocked |
| Avalon | mpe1 | 3 | 0 | blocked | blocked | blocked | blocked | blocked |
| AxisCameras | mpe1 | 0 | 7 | pass | pass | pass | blocked | blocked |
| Backdrop | mpe1 | 2 | 0 | pass | pass | n/a | blocked | blocked |
| BackupSettings | mpe1 | 1 | 0 | pass | pass | n/a | blocked | blocked |
| BingImage | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| CallerId | mpe1 | 1 | 0 | pass | pass | n/a | blocked | blocked |
| CECRemote | mpe1 | 1 | 0 | pass | pass | n/a | blocked | blocked |
| CentralizedDatabase | mpe1 | 0 | 1 | blocked | blocked | blocked | blocked | blocked |
| ClickfinderProgramGuide | mpe1 | 0 | 2 | pass | pass | blocked | blocked | blocked |
| ComSkipMonitored | mpe1 | 0 | 0 | pass | pass | n/a | blocked | blocked |
| Connect4 | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| DownloadCentral | mpe1 | 0 | 1 | blocked | blocked | blocked | blocked | blocked |
| DVDArt Plugin | mpe1 | 5 | 0 | pass | pass | n/a | blocked | blocked |
| EpgCleaner | mpe1 | 0 | 0 | pass | pass | n/a | blocked | blocked |
| FanartHandler | mpe1 | 1 | 0 | blocked | blocked | blocked | blocked | blocked |
| FileExplorer | mpe1 | 0 | 3 | blocked | blocked | blocked | blocked | blocked |
| FritzBox | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| Frustration | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| GUIWikipedia | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| HebrewSubtitleDownloader | mpe1 | 0 | 2 | pass | pass | pass | blocked | blocked |
| HTPCInfo | layout_zip | 0 | 1 | pass | pass | pass | blocked | blocked |
| IMDbPlus | mpe1 | 0 | 1 | blocked | blocked | blocked | blocked | blocked |
| IntelligentFrameCorrection | mpe1 | 1 | 1 | pass | pass | n/a | blocked | blocked |
| LatestMediaHandler | mpe1 | 1 | 0 | blocked | blocked | blocked | blocked | blocked |
| ListeningTo | mpe1 | 2 | 0 | pass | pass | n/a | blocked | blocked |
| MailTip | mpe1 | 0 | 9 | pass | pass | pass | blocked | blocked |
| MediaTip | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| MessagePlugin | mpe1 | 1 | 0 | pass | pass | n/a | blocked | blocked |
| MovingPictures | mpe1 | 0 | 3 | pass | pass | pass | blocked | blocked |
| MovPicNFO | mpe1 | 0 | 0 | pass | n/a | n/a | blocked | blocked |
| mp-transmission | mpe1 | 0 | 3 | pass | pass | pass | blocked | blocked |
| MP-TVSeries | mpe1 | 0 | 1 | blocked | blocked | blocked | blocked | blocked |
| MPCleaner | mpe1 | 1 | 0 | blocked | blocked | blocked | blocked | blocked |
| MPEIPlugin | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| mpNZB | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| MPSync | mpe1 | 3 | 0 | pass | pass | n/a | blocked | blocked |
| MultiShortcut | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| MusicBrainzRating | mpe1 | 1 | 0 | pass | pass | n/a | blocked | blocked |
| MusicInfoHandler | mpe1 | 1 | 1 | pass | pass | n/a | blocked | blocked |
| MusicRatingUpdater | mpe1 | 1 | 0 | pass | pass | n/a | blocked | blocked |
| Mustayaluca | mpe1 | 2 | 1 | blocked | blocked | blocked | blocked | blocked |
| mvCentral | mpe1 | 0 | 3 | pass | pass | pass | blocked | blocked |
| MyAlarm | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| MyEmulators | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| MyFilms | mpe1 | 0 | 4 | blocked | blocked | blocked | blocked | blocked |
| MyHexxagon | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| MyLyrics | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| MyMenu | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| MyMPlayer | mpe1 | 0 | 2 | pass | pass | blocked | blocked | blocked |
| MyPipes | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| MyPrograms | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| MyShares | mpe1 | 1 | 0 | pass | pass | n/a | blocked | blocked |
| MySleepTimer | mpe1 | 0 | 2 | pass | pass | n/a | blocked | blocked |
| MyTorrents | mpe1 | 0 | 9 | blocked | blocked | blocked | blocked | blocked |
| myTvNiveauChecker | mpe1 | 1 | 0 | pass | pass | n/a | blocked | blocked |
| MyVideoImporter | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| NetworkDriveReconnector | mpe1 | 1 | 0 | pass | pass | n/a | blocked | blocked |
| NotificationBar | mpe1 | 0 | 1 | pass | pass | n/a | blocked | blocked |
| OneButtonMusic | mpe1 | 1 | 0 | pass | pass | n/a | blocked | blocked |
| PowerControl | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| RadioTime | mpe1 | 0 | 2 | pass | pass | pass | blocked | blocked |
| ScreenControl | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| ShortCuter | mpe1 | 0 | 1 | pass | pass | n/a | blocked | blocked |
| ShowTimes | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| SleepControl | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| SpectrumAnalyzer | mpe1 | 1 | 0 | pass | pass | n/a | blocked | blocked |
| StreamedMP | mpe1 | 0 | 0 | pass | n/a | n/a | blocked | blocked |
| SubCentral | mpe1 | 0 | 3 | blocked | blocked | blocked | blocked | blocked |
| SubtitleDownloader | mpe1 | 0 | 0 | pass | n/a | n/a | blocked | blocked |
| TitanExtended | mpe1 | 0 | 0 | pass | n/a | n/a | blocked | blocked |
| Trailers | mpe1 | 0 | 1 | blocked | blocked | blocked | blocked | blocked |
| Trakt | mpe1 | 0 | 1 | blocked | blocked | blocked | blocked | blocked |
| Translator | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| TsBufferExtractor | mpe1 | 0 | 0 | pass | pass | n/a | blocked | blocked |
| TV-Movie-EPG-Import-PP | mpe1 | 0 | 0 | pass | pass | n/a | blocked | blocked |
| TVWishList | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| UpdateControl | mpe1 | 1 | 0 | pass | pass | n/a | blocked | blocked |
| VeraControl | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| VideoBackgroundAutoSwitcher | mpe1 | 1 | 0 | pass | pass | n/a | blocked | blocked |
| VoiceMemo | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| VolumeControl | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| WatchedSynchronizer | mpe1 | 1 | 0 | blocked | blocked | blocked | blocked | blocked |
| WiFiManager | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| WifiRemote | mpe1 | 2 | 0 | blocked | blocked | blocked | blocked | blocked |
| WorldClock | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| WorldNews | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| WorldPlaces | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| WorldWeather | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |
| Xtreme | mpe1 | 2 | 1 | pass | pass | n/a | blocked | blocked |
| Yahtzee | mpe1 | 0 | 1 | pass | pass | pass | blocked | blocked |

## Legend
- **P0 Paket**: MPE1 installierbar / Preflight auf sauberem 1.39-Ziel
- **P1 Load**: Plugin-DLL wird geladen, Prozess startet, kein paketbezogener Fehler
- **P2 UI**: Hauptfenster über Fenster-ID geöffnet und gerendert (benötigt Manifest-Fenster-ID)
- **P3 Funktion**: Fixture-Schritte/Assertions aus Manifest ausgeführt
- **P4 Integration**: Test im voll installierten Client / Skin-Matrix
- `pending` bedeutet ausdrücklich **nicht** „fertig“; `n/a` gilt z. B. für Prozess-Plugins ohne GUI.
