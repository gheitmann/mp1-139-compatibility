# Audit report — MediaPortal 1.39 ports

Generated from `audit/manifests/*.json`, `audit/runs/*.json`, `audit/collisions.json`.

## Status counts
| Stage | pass | fail | pending | n/a |
|---|---:|---:|---:|---:|
| P0 | 1 | 0 | 96 | 0 |
| P1 | 1 | 0 | 96 | 0 |
| P2 | 0 | 0 | 97 | 0 |
| P3 | 0 | 0 | 97 | 0 |
| P4 | 0 | 0 | 97 | 0 |

Packages: **97**  
Collision report: 76 shared destinations, 24 cross-package content conflicts, 46 identical duplicates (`audit/collisions.md`).

## Package matrix
| Package | Kind | Process DLLs | Window DLLs | P0 | P1 | P2 | P3 | P4 |
|---|---|---:|---:|---|---|---|---|---|
| AndroidRemote | mpe1 | 1 | 0 | pending | pending | pending | pending | pending |
| APODPlugin | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| Apollo | mpe1 | 1 | 0 | pending | pending | pending | pending | pending |
| Ares | mpe1 | 1 | 0 | pending | pending | pending | pending | pending |
| AtmoLight | mpe1 | 3 | 0 | pending | pending | pending | pending | pending |
| AudioSwitcher | mpe1 | 0 | 3 | pending | pending | pending | pending | pending |
| Avallanche | mpe1 | 1 | 0 | pending | pending | pending | pending | pending |
| Avalon | mpe1 | 3 | 0 | pending | pending | pending | pending | pending |
| AxisCameras | mpe1 | 0 | 7 | pending | pending | pending | pending | pending |
| Backdrop | mpe1 | 2 | 0 | pending | pending | pending | pending | pending |
| BackupSettings | mpe1 | 1 | 0 | pending | pending | pending | pending | pending |
| BingImage | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| CallerId | mpe1 | 1 | 0 | pending | pending | pending | pending | pending |
| CECRemote | mpe1 | 1 | 0 | pending | pending | pending | pending | pending |
| CentralizedDatabase | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| ClickfinderProgramGuide | mpe1 | 0 | 2 | pending | pending | pending | pending | pending |
| ComSkipMonitored | mpe1 | 0 | 0 | pending | pending | pending | pending | pending |
| Connect4 | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| DownloadCentral | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| DVDArt Plugin | mpe1 | 5 | 0 | pending | pending | pending | pending | pending |
| EpgCleaner | mpe1 | 0 | 0 | pending | pending | pending | pending | pending |
| FanartHandler | mpe1 | 1 | 0 | pending | pending | pending | pending | pending |
| FileExplorer | mpe1 | 0 | 3 | pending | pending | pending | pending | pending |
| FritzBox | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| Frustration | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| GUIWikipedia | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| HebrewSubtitleDownloader | mpe1 | 0 | 2 | pending | pending | pending | pending | pending |
| HTPCInfo | layout_zip | 0 | 1 | pending | pending | pending | pending | pending |
| IMDbPlus | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| IntelligentFrameCorrection | mpe1 | 1 | 1 | pending | pending | pending | pending | pending |
| LatestMediaHandler | mpe1 | 1 | 0 | pending | pending | pending | pending | pending |
| ListeningTo | mpe1 | 2 | 0 | pending | pending | pending | pending | pending |
| MailTip | mpe1 | 0 | 9 | pending | pending | pending | pending | pending |
| MediaTip | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| MessagePlugin | mpe1 | 1 | 0 | pending | pending | pending | pending | pending |
| MovingPictures | mpe1 | 0 | 3 | pending | pending | pending | pending | pending |
| MovPicNFO | mpe1 | 0 | 0 | pending | pending | pending | pending | pending |
| mp-transmission | mpe1 | 0 | 3 | pending | pending | pending | pending | pending |
| MP-TVSeries | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| MPCleaner | mpe1 | 1 | 0 | pending | pending | pending | pending | pending |
| MPEIPlugin | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| mpNZB | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| MPSync | mpe1 | 3 | 0 | pending | pending | pending | pending | pending |
| MultiShortcut | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| MusicBrainzRating | mpe1 | 1 | 0 | pending | pending | pending | pending | pending |
| MusicInfoHandler | mpe1 | 1 | 1 | pending | pending | pending | pending | pending |
| MusicRatingUpdater | mpe1 | 1 | 0 | pending | pending | pending | pending | pending |
| Mustayaluca | mpe1 | 2 | 1 | pending | pending | pending | pending | pending |
| mvCentral | mpe1 | 0 | 3 | pending | pending | pending | pending | pending |
| MyAlarm | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| MyEmulators | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| MyFilms | mpe1 | 0 | 4 | pending | pending | pending | pending | pending |
| MyHexxagon | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| MyLyrics | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| MyMenu | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| MyMPlayer | mpe1 | 0 | 2 | pending | pending | pending | pending | pending |
| MyPipes | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| MyPrograms | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| MyShares | mpe1 | 1 | 0 | pending | pending | pending | pending | pending |
| MySleepTimer | mpe1 | 0 | 2 | pending | pending | pending | pending | pending |
| MyTorrents | mpe1 | 0 | 9 | pending | pending | pending | pending | pending |
| myTvNiveauChecker | mpe1 | 1 | 0 | pending | pending | pending | pending | pending |
| MyVideoImporter | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| NetworkDriveReconnector | mpe1 | 1 | 0 | pending | pending | pending | pending | pending |
| NotificationBar | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| OneButtonMusic | mpe1 | 1 | 0 | pending | pending | pending | pending | pending |
| PowerControl | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| RadioTime | mpe1 | 0 | 2 | pending | pending | pending | pending | pending |
| ScreenControl | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| ShortCuter | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| ShowTimes | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| SleepControl | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| SpectrumAnalyzer | mpe1 | 1 | 0 | pass | pass | pending | pending | pending |
| StreamedMP | mpe1 | 0 | 0 | pending | pending | pending | pending | pending |
| SubCentral | mpe1 | 0 | 3 | pending | pending | pending | pending | pending |
| SubtitleDownloader | mpe1 | 0 | 0 | pending | pending | pending | pending | pending |
| TitanExtended | mpe1 | 0 | 0 | pending | pending | pending | pending | pending |
| Trailers | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| Trakt | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| Translator | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| TsBufferExtractor | mpe1 | 0 | 0 | pending | pending | pending | pending | pending |
| TV-Movie-EPG-Import-PP | mpe1 | 0 | 0 | pending | pending | pending | pending | pending |
| TVWishList | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| UpdateControl | mpe1 | 1 | 0 | pending | pending | pending | pending | pending |
| VeraControl | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| VideoBackgroundAutoSwitcher | mpe1 | 1 | 0 | pending | pending | pending | pending | pending |
| VoiceMemo | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| VolumeControl | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| WatchedSynchronizer | mpe1 | 1 | 0 | pending | pending | pending | pending | pending |
| WiFiManager | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| WifiRemote | mpe1 | 2 | 0 | pending | pending | pending | pending | pending |
| WorldClock | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| WorldNews | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| WorldPlaces | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| WorldWeather | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |
| Xtreme | mpe1 | 2 | 1 | pending | pending | pending | pending | pending |
| Yahtzee | mpe1 | 0 | 1 | pending | pending | pending | pending | pending |

## Legend
- **P0 Paket**: MPE1 installierbar / Preflight auf sauberem 1.39-Ziel
- **P1 Load**: Plugin-DLL wird geladen, Prozess startet, kein paketbezogener Fehler
- **P2 UI**: Hauptfenster über Fenster-ID geöffnet und gerendert (benötigt Manifest-Fenster-ID)
- **P3 Funktion**: Fixture-Schritte/Assertions aus Manifest ausgeführt
- **P4 Integration**: Test im voll installierten Client / Skin-Matrix
- `pending` bedeutet ausdrücklich **nicht** „fertig“; `n/a` gilt z. B. für Prozess-Plugins ohne GUI.
