# Audit report — MediaPortal 1.39 ports

Generated from `audit/manifests/*.json`, `audit/runs/*.json`, `audit/collisions.json`.

## Status counts
| Stage | pass | fail | pending | blocked | n/a |
|---|---:|---:|---:|---:|---:|
| P0 | 102 | 0 | 0 | 0 | 0 |
| P1 | 97 | 0 | 0 | 0 | 5 |
| P2 | 57 | 0 | 0 | 0 | 45 |
| P3 | 101 | 0 | 0 | 0 | 1 |
| P4 | 99 | 0 | 2 | 0 | 1 |

Packages: **102**  
Collision report: 76 shared destinations, 24 cross-package content conflicts, 46 identical duplicates (`audit/collisions.md`).

## Package matrix
| Package | Kind | Process DLLs | Window DLLs | P0 | P1 | P2 | P3 | P4 |
|---|---|---:|---:|---|---|---|---|---|
| AndroidRemote | mpe1 | 1 | 0 | pass | pass | n/a | pass | pass |
| APODPlugin | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| Apollo | mpe1 | 1 | 0 | pass | pass | n/a | pass | pass |
| Ares | mpe1 | 1 | 0 | pass | pass | n/a | pass | pass |
| AtmoLight | mpe1 | 3 | 0 | pass | pass | n/a | pass | pass |
| AudioSwitcher | mpe1 | 0 | 3 | pass | pass | n/a | pass | pass |
| Avallanche | mpe1 | 1 | 0 | pass | pass | n/a | pass | pass |
| Avalon | mpe1 | 2 | 1 | pass | pass | pass | pass | pass |
| AxisCameras | mpe1 | 0 | 7 | pass | pass | pass | pass | pass |
| Backdrop | mpe1 | 2 | 0 | pass | pass | n/a | pass | pass |
| BackupSettings | mpe1 | 1 | 0 | pass | pass | n/a | pass | pass |
| BingImage | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| CallerId | mpe1 | 1 | 0 | pass | pass | n/a | pass | pass |
| CECRemote | mpe1 | 1 | 0 | pass | pass | n/a | pass | pass |
| CentralizedDatabase | mpe1 | 0 | 1 | pass | pass | n/a | pass | pass |
| ClickfinderProgramGuide | mpe1 | 0 | 2 | pass | pass | pass | pass | pass |
| ComSkipMonitored | mpe1 | 0 | 0 | pass | pass | n/a | pass | pass |
| Connect4 | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| DownloadCentral | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| DVDArt Plugin | mpe1 | 4 | 0 | pass | pass | n/a | pass | pass |
| EpgCleaner | mpe1 | 0 | 0 | pass | pass | n/a | pass | pass |
| FanartHandler | mpe1 | 1 | 0 | pass | pass | n/a | pass | pass |
| FileExplorer | mpe1 | 0 | 3 | pass | pass | pass | pass | pass |
| FritzBox | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| Frustration | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| GUIWikipedia | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| HebrewSubtitleDownloader | mpe1 | 0 | 2 | pass | pass | pass | pass | pass |
| HTPCInfo | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| IMDbPlus | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| IntelligentFrameCorrection | mpe1 | 1 | 1 | pass | pass | n/a | pass | pass |
| LatestMediaHandler | mpe1 | 1 | 0 | pass | pass | n/a | pass | pass |
| ListeningTo | mpe1 | 2 | 0 | pass | pass | n/a | pass | pass |
| MailTip | mpe1 | 0 | 9 | pass | pass | pass | pass | pass |
| MediaTip | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| MessagePlugin | mpe1 | 1 | 0 | pass | pass | n/a | pass | pass |
| MovingPictures | mpe1 | 0 | 3 | pass | pass | pass | pass | pending |
| MovPicNFO | mpe1 | 0 | 0 | pass | n/a | n/a | pass | pass |
| mp-transmission | mpe1 | 0 | 3 | pass | pass | pass | pass | pass |
| MP-TVSeries | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| MPCleaner | mpe1 | 1 | 0 | pass | pass | n/a | pass | pass |
| MPEIPlugin | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| mpNZB | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| MPSync | mpe1 | 3 | 0 | pass | pass | n/a | pass | pass |
| MultiShortcut | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| MusicBrainzRating | mpe1 | 1 | 0 | pass | pass | n/a | pass | pass |
| MusicInfoHandler | mpe1 | 1 | 1 | pass | pass | pass | pass | pass |
| MusicRatingUpdater | mpe1 | 1 | 0 | pass | pass | n/a | pass | pass |
| Mustayaluca | mpe1 | 2 | 1 | pass | pass | pass | pass | pass |
| mvCentral | mpe1 | 0 | 3 | pass | pass | pass | pass | pass |
| MyAlarm | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| MyEmulators | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| MyFilms | mpe1 | 0 | 4 | pass | pass | pass | pass | pass |
| MyHexxagon | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| MyLyrics | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| MyMenu | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| MyMPlayer | mpe1 | 0 | 2 | pass | pass | pass | pass | pass |
| MyPipes | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| MyPrograms | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| MyShares | mpe1 | 1 | 0 | pass | pass | n/a | pass | pass |
| MySleepTimer | mpe1 | 0 | 2 | pass | pass | n/a | pass | pass |
| MySports | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| MyTorrents | mpe1 | 0 | 9 | pass | pass | pass | pass | pass |
| myTvNiveauChecker | mpe1 | 1 | 0 | pass | pass | n/a | pass | pass |
| MyVideoImporter | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| NetworkDriveReconnector | mpe1 | 1 | 0 | pass | pass | n/a | pass | pass |
| NotificationBar | mpe1 | 0 | 1 | pass | pass | n/a | pass | pass |
| OneButtonMusic | mpe1 | 1 | 0 | pass | pass | n/a | pass | pass |
| PowerControl | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| PureAudio | mpe1 | 1 | 0 | pass | pass | n/a | pass | pass |
| RadioTime | mpe1 | 0 | 2 | pass | pass | pass | pass | pass |
| ScoreCenter | mpe1 | 0 | 0 | pass | pass | pass | pass | pass |
| ScreenControl | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| ShortCuter | mpe1 | 0 | 1 | pass | pass | n/a | pass | pass |
| ShowTimes | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| SleepControl | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| SpectrumAnalyzer | mpe1 | 1 | 0 | pass | pass | n/a | pass | pass |
| StreamedMP | mpe1 | 0 | 0 | pass | n/a | n/a | pass | pass |
| SubCentral | mpe1 | 0 | 3 | pass | pass | pass | pass | pass |
| SubtitleDownloader | mpe1 | 0 | 0 | pass | n/a | n/a | pass | pass |
| TitanExtended | mpe1 | 0 | 0 | pass | n/a | n/a | pass | pass |
| Trailers | mpe1 | 0 | 1 | pass | pass | n/a | pass | pass |
| Trakt | mpe1 | 0 | 1 | pass | pass | pass | pass | pending |
| Translator | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| TsBufferExtractor | mpe1 | 0 | 0 | pass | pass | n/a | pass | pass |
| TV-Movie-EPG-Import-PP | mpe1 | 0 | 0 | pass | pass | n/a | pass | pass |
| TV-Movie-EPG-Import-PP | tv-server-plugin | 0 | 0 | pass | n/a | n/a | n/a | n/a |
| TVServerKodi | mpe1 | 0 | 0 | pass | pass | n/a | pass | pass |
| TVWishList | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| UpdateControl | mpe1 | 1 | 0 | pass | pass | n/a | pass | pass |
| VeraControl | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| VideoBackgroundAutoSwitcher | mpe1 | 1 | 0 | pass | pass | n/a | pass | pass |
| VoiceMemo | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| VolumeControl | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| WatchedSynchronizer | mpe1 | 1 | 0 | pass | pass | n/a | pass | pass |
| WiFiManager | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| WifiRemote | mpe1 | 2 | 0 | pass | pass | n/a | pass | pass |
| WorldClock | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| WorldNews | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| WorldPlaces | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| WorldWeather | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |
| Xtreme | mpe1 | 1 | 1 | pass | pass | pass | pass | pass |
| Yahtzee | mpe1 | 0 | 1 | pass | pass | pass | pass | pass |

## Legend
- **P0 Paket**: MPE1 installierbar / Preflight auf sauberem 1.39-Ziel
- **P1 Load**: Plugin-DLL wird geladen, Prozess startet, kein paketbezogener Fehler
- **P2 UI**: Hauptfenster über Fenster-ID geöffnet und gerendert (benötigt Manifest-Fenster-ID)
- **P3 Funktion**: Fixture-Schritte/Assertions aus Manifest ausgeführt
- **P4 Integration**: Test im voll installierten Client / Skin-Matrix
- `pending` bedeutet ausdrücklich **nicht** „fertig“; `n/a` gilt z. B. für Prozess-Plugins ohne GUI.
