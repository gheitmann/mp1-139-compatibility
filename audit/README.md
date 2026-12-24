# 1.39 port audit framework

## Why this exists

The compatibility list uses **✅ 1.39** as a release indicator: a package exists,
preflight passed and the client smoke test loaded its DLLs. It is **not** a proof
that every feature works. This directory records reproducible evidence in five
stages instead of one binary check.

| Stage | Meaning | Evidence |
|---|---|---|
| P0 | Package installable | Preflight against a clean 1.39 baseline |
| P1 | Loads/starts | Clean isolated client log: DLL loaded, process plugin started, no package error |
| P2 | UI renders | Main window opened by window id, screenshot archived |
| P3 | Core function | Fixture/assertions in the manifest (log, files, DB, mock) |
| P4 | Integration/skins | Full installed client and skin matrix without collisions |

`pending` means "not audited yet", not "working". `n/a` means the stage does not
apply (e.g. a process plugin has no GUI window). Hardware/external services are
listed separately in each manifest and must never be marked pass without evidence.

## Clean baselines

`C:\OpenCode\audit-base-x64` and `C:\OpenCode\audit-base-x86` are pristine
MediaPortal 1.39 clients assembled from the unpacked 1.39 installers with
`assemble_client.py`. They contain no ported plugins, a minimal valid
`MediaPortal.xml` and a `MediaPortalDirs.xml` pointing to themselves. The runner
copies a baseline into `audit-runs/` per test, so the baseline is never mutated.

The special 11 KB padding / `MediaPortal.xml` size rule: MediaPortal rejects
configuration files smaller than 10,000 bytes and starts Configuration instead;
the runner pads newly written audit configs accordingly.

`audit-base-x86` carries the System.Data.SQLite 1.0.118 managed wrapper and its
matching native `x86\SQLite.Interop.dll` (Stub.System.Data.SQLite.Core.NetFramework
1.0.118). Without the interop file SQLite-based plugins throw
`DllNotFoundException: SQLite.Interop.dll` in the x86 client; `audit-base-x64`
uses the monolithic System.Data.SQLite 1.0.117 assembly and needs no separate
interop file.

## Commands

```text
python C:\OpenCode\mp-tools\audit_collisions.py
python C:\OpenCode\mp-tools\gen_audit_manifests.py
python C:\OpenCode\mp-tools\audit_runner.py --manifest audit/manifests/<id>.json --arch x64
python C:\OpenCode\mp-tools\audit_runner.py --manifest audit/manifests/<id>.json --arch x86
python C:\OpenCode\mp-tools\audit_report.py
python C:\OpenCode\mp-tools\audit_skins.py
python C:\OpenCode\mp-tools\audit_skin_matrix.py
python C:\OpenCode\mp-tools\audit_p4_windows.py --arch x64 --skins all --plugins all --wait 70
python C:\OpenCode\mp-tools\summarize_p4_windows.py
```

Results are written to `audit/runs/<id>-<arch>.json`, `audit/manifests/<id>.json`,
`audit/status.json`, `audit/AUDIT-REPORT.md`, `audit/collisions.md` and
`audit/skin_coverage.md`.

### Runner notes

- Use the Python interpreter that has Pillow installed (`python`, 3.15 here; the
  Hermes `python3` 3.14 build has no PIL). `capture_window.py` runs under
  `sys.executable`; without PIL it exits immediately and the previous PNG stays
  on disk while the run reports success.
- `assert_log_contains` steps double as wait tokens: the runner waits for every
  such line before it sends manifest `keys`. Lines that only appear after key
  input must use `assert_log_regex`, otherwise the wait loop runs into its
  timeout and the keys are sent late.
- `mp_entries` sets `MediaPortal.xml` sections before launch. Plugins that check
  an enable flag in `GUI_MSG_WINDOW_INIT` (external players, e.g.
  `plugins`/`MPlayer=yes`) never reach the window init line until that entry is
  set.

## Findings (17 Dec 2026)

The bullet list below is the initial survey snapshot and historical detail;
the traceable current status lives in `AUDIT-REPORT.md`, `status.json` and
`CLOSURE.md`. Final status as of 2026-12-23 (100 packages): P0 100 pass / 0 fail,
P1 96 pass / 0 fail / 4 n/a, P2 56 pass / 0 blocked / 44 n/a, P3 100 pass /
0 blocked, P4 100 pass / 0 blocked, pending 0. P0 optional plugin/editor assembly
references are recorded as warnings; own runtime dependencies must resolve.
WifiRemote 0.8.5.2027 bundles zxing.dll 0.16.9.0.
P4 skin matrix (2026-12-21): 26 selectable skin roots pass on x64 and x86 in the
115-package full clients; see `audit/p4/README.md` and `contact-{x64,x86}.png`.
Static window-plugin x selectable-skin matrix (2026-12-23): `audit_skin_matrix.py`
generates `skin_plugin_matrix.md/.json/.csv` for all 56 window plugins (process
plugins filtered) with window ids, canonical control ids, skin resolution and
missing-control contracts; 10 of 26 selectable skins currently receive plugin
skin files from packages, 16 receive none before 23 December; after per-skin
layout packages for APODPlugin 1.0.7.4, BingImage 1.0.7, MailTip 2.1.1,
MediaTip 2.1.1, PowerControl 1.0.2, ScreenControl 1.0.4, SleepControl 1.0.4,
VoiceMemo 1.0.2, VolumeControl 1.0.3, WorldClock 2.0.3, WorldNews 2.1.5,
WorldPlaces 2.1.9, GUIWikipedia 1.39.0.7, ShowTimes 1.5.19 and
HTPCInfo 2.0.17.999, MyAlarm 1.1.8.0, RadioTime 0.7.1.999, MyFilms 6.1.5.0,
MyLyrics 2.2.2.312 (local fixed release), WorldWeather 1.3.2.999, IMDbPlus
2.1.0.583, Connect4 0.4.2.0, MyHexxagon 0.4.3.0, Yahtzee 0.3.1.0, mpNZB
1.5.6.999, MyPipes 0.1.1.0, SubCentral 1.2.11.999, FileExplorer 1.7.1.999
MyPrograms 1.0.3.0, Frustration 0.3.1.0 and mp-transmission 0.5.0.0 (26/26
each, MySports 1.0.1.0, ClickfinderProgramGuide 1.6.4.1005, Trakt 6.0.9.0,
AxisCameras 1.4.0.999, DownloadCentral 1.0.6.0, FritzBox 1.0.1.0, MPEIPlugin
(Extensions 1.6.0.16), MusicInfoHandler 1.0.0.999, MyEmulators 1.0.0.999,
MyMPlayer 1.0.0.999, MyVideoImporter 1.2.1.0, Translator 1.0.1.0, VeraControl
1.0.0.999, WiFiManager 1.0.0.999, MovingPictures 1.9.0.3, MP-TVSeries 4.6.0.0,
mvCentral 1.1.0.0, TVWishList 1.4.7.0, MyTorrents 1.3.83.0, Avalon 1.5.4.0,
Mustayaluca 0.6.4.0 and Xtreme 1.9.3.0) all 26 selectable skins have at least
one package-provided plugin skin file (1378 plugin/skin pairs).
### Non-skin window plugins

MyMenu (window id 5678), MultiShortcut (26001) and HebrewSubtitleDownloader
(34171) expose MediaPortal setup/action/provider functionality without a skin
contract: MyMenu has `ISetupForm` and no `LoadSkin` call (configuration is
`%Config%\myMenu.xml`); MultiShortcut `Init()` returns false and `OnPageLoad()`
launches processes instead of loading skin controls; HebrewSubtitleDownloader
only registers SubtitleDownloader providers and a WinForms `SetupForm`, returns
`GetHome(...)=false` and has no skin XML. Their runtime window-id checks pass
26/26 on x64/x86, but no package-provided per-skin layout file exists to count;
static coverage is n/a rather than 0/26.
 MovingPictures, MP-TVSeries, mvCentral, MyMenu,
TVWishList, MultiShortcut, HebrewSubtitleDownloader and MyTorrents deliberately
ship no per-skin package files: their skins are maintained by the skin packages
or bundled as universal/plugin-local skins (MovingPictures commit 1a166b4
removed the bundled Titan base skins). Their runtime coverage is 26/26 in the
P4 matrix. Runtime per-skin plugin-window checks
use `audit_p4_windows.py` (individual cases) or `audit_p4_sweep.py` (one
client per skin with automatic restarts; sweep configs set
`general/minimizeonstartup=yes`, so the client minimizes to tray and does not
block the desktop); full x64 results are in
`audit/p4-windows/README.md` / `README-x86.md` and
`p4-windows-{x64,x86}.json/.csv`: full x64 and x86 runs each completed 1456
cases, 1456 opened with the expected window token across 26 skins, 0 not
opened, 0 missing-control cases and 0 skin-error cases after the 23 December
fixes (MP1-139-SkinControlCompat 1.0.0 adds hidden stub controls id 19
searchButton and id 20 scanNewMoviesButton to MovingPictures aMPed/Apollo
layouts; regenerated package 582,275 B, 222 files, including common.time.xml for Black & White 1080 and full-run hidden control stubs): MyTorrents 1.3.82 uses window id 15980 (MyMenu keeps 5678) and
CentralizedDatabase 0.6.0.1000 uses 15981; the additive
`MP1-139-SkinControlCompat-1.0.0.mpe1` package supplies hidden control stubs
for 212 skin XML files, and Titan/Avalon gained the missing
`common.overlays.xml` / `common.fanart.MvCentral.xml` includes.

- 98 packages in the audit inventory (96 installed releases plus DVDArt 1.0.5.999 and the official TVServerKodi 1.25.0.143 package).
- Collision scan: 76 destinations written by more than one package, **24
  cross-package content conflicts**, 46 identical duplicates.
- P0: **81 pass / 17 fail** on clean x64+x86 baseline. Failure categories:
  optional plugin dependencies, external/unresolved dependencies, architecture
  variants, and TV-Server-only payloads. MPCleaner left the failure list in 1.1.2.0
  (P0+P1 pass x64+x86).
- P1: 90 pass on x64 and x86, 4 `n/a` (MovPicNFO standalone EXE;
  StreamedMP/SubtitleDownloader/TitanExtended skin/resource packages), 4 fail
  (centralizeddatabase, downloadcentral, imdbplus: missing optional plugin
  assembly at plugin/window init; watchedsynchronizer: MP-TVSeries missing at
  Start()).
- P2: 50 pass, 41 `n/a` (process/no-GUI packages), 7 blocked and 0 fail
  (SubCentral: window init on Titan, but the package ships no 1.39 skin file
  and the plugin shows CannotLoadSkin). Includes
  WiFiManager: its clean-client window init stops before any rendered frame
  (`Window: WiFiManager.GuiWifiManager init` is the last MPMain line, host has
  no wireless interface), so the earlier token-only pass was withdrawn. The
  axiscameras, mvcentral and mylyrics P2 passes were re-verified with full
  1952x1148 screenshots on x64 and x86 (AxisCameras: ENTER dismisses the
  empty-state No Cameras dialog). MyPrograms P2 was withdrawn from pass to
  blocked: its earlier pass armed ID 1206 (the ProgramInfo dialog
  GUIFileInfo) and its screenshot showed `Missing or invalid file:
  ...DialogFileInfo.xml`; the real main window is ID 3 (GUIPrograms) and on
  the clean Titan baseline OnPageLoad/Render throw NullReferenceException
  because stock 1.39 skins ship no myprograms.xml and the port package ships
  no 1.39 skin files. MyHexxagon P2 was withdrawn from pass to blocked: the
  package ships skin files only for Blue3 and Blue3wide (not present in the
  1.39 baselines, which have DefaultWideHD and Titan), and the archived x64
  and x86 screenshots show the error page `Missing or invalid file:
  ...\data\skin\Titan\MyHexxagon.xml`; the window init token alone was the
  earlier pass basis; resolved in MyHexxagon 0.4.2.0 with new 1920x1080 Titan and DefaultWideHD skin files (P2 pass x64+x86). MyPrograms P2 resolved in 1.0.2.0 with 1920x1080 Titan and DefaultWideHD skin files and the base view-handler binding (window 3 renders FixtureApp, P2 pass x64+x86; the earlier ID 1206 pass and the skin-less NullReferenceException are recorded above). MyMPlayer P2 resolved 2026-12-18: the plugin checks MediaPortal.xml plugins MPlayer=yes on GUI_MSG_WINDOW_INIT and aborts into a GUIDialogOK otherwise (which is why earlier trials saw no window init); with the external player enabled and the config fixtures the window renders on the shipped Titan skin (P2 pass x64+x86). MyMenu P2 stands: it has no window skin by design and
  the P3 run exercised its global hotkey menu. ShowTimes P2 was re-verified after its earlier Titan
  screenshot turned out to be a `Missing or invalid file ...\skin\Titan\
  ShowTimesGUI.xml` stub (the package ships skin files only for
  [DEFAULT]/DefaultWideHD/Apollo/Backdrop/PureVisionHD); the runner's new
  manifest `skin` override re-ran it on DefaultWideHD with a rendered window
  screenshot.
- P3: 82 pass; P4: 82 pass (full-install skin matrix with 82 packages; WifiRemote 0.8.5.2026 P3 pass x64+x86: TCP client sends identify/requeststatus/requestnowplaying/volume/plugins to 127.0.0.1:8017 and asserts welcome Server_Version 17, authenticationresponse Success true, CurrentModule Basic home, WindowId 35 and plugin Music 501; LatestMediaHandler 2.5.0.2026 P3 pass x64+x86: MusicDatabaseV14.db3 fixture track + share fixtures, FixtureLmhProps.dll dumps #latestMediaHandler.music.hasnew=true, latest.enabled=true, latest.mode=latests, latest1.thumb=DefaultAudioBig.png and the plugin log reports Received: 1 songs / Has new: true; MusicInfoHandler 2.0.0.4 fixture on x64+x86: MusicDatabaseV14.db3 with artist Fixture Artist, albumartist Fixture AlbumArtist and track Fixture Album / Fixture Track, empty artistinfo/albuminfo; both clean clients log MusicInfoHandler: Starting, Processing Artist/Album, AllmusicScraper. Searching-Artist: Fixture Artist, Lookups complete; window 1599 keys ENTER/DOWN/ENTER -> Looking up Artist: Fixture Artist, GUIDialogProgress 101, Unable to get artist details, GUIDialogOK 2002; screenshots show the Missing Artists list with Fixture Artist and the "No artists found!" dialog; www.allmusic.com answers HTTP 403 to the scraper today; x64 log errors 0, x86 1 baseline; MusicBrainzRating 1.2.0.0 fixture on x64+x86: playback/key path verified, GetMusicBrainzTrackID TrackID found, REMOTE_3 SubmitRating POST reaches MusicBrainz and gets HTTP 403 from the retired WS/1 API, POPM write skipped by the plugin's own Playing guard; P3 evidence: Avallanche 1.6.1.0 skin package on x64+x86 (2131 files installed, AvallancheEditor.dll 1.4.0.0 loads and starts; both clean clients log `Main: Skin is Avallanche using theme Skin default` and `Window: WindowPlugins.home.GUIBasicHome init`, 0 `SKIN: Missing`, 1952x1148 Basic Home screenshots, Main: Exiting; x64 log errors 0, x86 1 baseline FilterChecker TsReader.ax; P0 stays fail on the bundled editor's legacy optional assembly references, kept not stripped); FileExplorer 1.7.0.999 fixture on x64+x86 (config template Trashbin=no and default folder {work}\fixture_fe; fixture folder FixtureDoc.txt + ZZ_FixtureKeep.txt; keys select FixtureDoc.txt, open the Menu left GUIDialogMenu 2012, choose Delete and confirm both GUIDialogYesNo prompts; FixtureDoc.txt deleted permanently, ZZ_FixtureKeep.txt remains; final screenshots show only ZZ_FixtureKeep.txt; x64 log errors 0, x86 1 baseline; P0 stays fail on the clean target because File Explorer.dll references optional plugin assemblies MP-TVSeries/MovingPictures/Cornerstone, dependency-set preflight PASS; P1+P2+P3+P4 pass x64+x86); MyHexxagon 0.4.2.0: Titan skin renders, ENTER on the focused New Game button logs `MyHexx: new game started (mode=PlayerVsComputer, level=Easy, round=1)` on x64 and x86, screenshots show the initial 3+3 stones; MPCleaner Pictures-cleanup fixture on x64 and x86, orphan
  thumb deleted, 41 thumbs removed, logs retained; MultiShortcut program-launch
  fixture on x64 and x86, marker file written and content verified; MyAlarm
  alarm-scheduler fixture on x64 and x86, alarm fired and routed to the snooze
  dialog, with one wrong-thread LoadSkin log error from MyAlarm itself;
  MediaTip library-scan fixture on x64 and x86, exact counts `1 song(s),
  1 video(s), 2 picture(s), 4110 bytes`; NetworkDriveReconnector startup
  reconnect fixture on x64 and x86, configured missing SMB share logged the
  WNetAddConnection2 failure error 67 — negative path only; OneButtonMusic
  startup autoplay folder fixture on x64 and x86, logs `AutoPlay on startup.`
  and `Added 2 songs from folder <path>` with the non-music file ignored;
  MyVideoImporter movie-share scan fixture on x64 and x86, logs the folder scan,
  watcher and queued `FixtureMovie.mkv`, with IMDB lookup erroring on a missing
  grabber script in the clean baseline; MyEmulators SQLite emulator/ROM fixture
  on x64 and x86, window key sequence ENTER/DOWN/ENTER launches the configured
  emulator with the fixture ROM path and writes the marker file; MPSync
  folder-synchronization fixture on x64 and x86, nested files propagate from
  fixture_sync_client to fixture_sync_server with matching content; Backdrop
  DayNight startup fixture on x64 and x86, `data/DayNight.xml` (mode Day) logged
  `DayNight: Titan:False:day:night` — unsupported-skin negative path only;
  MySleepTimer timer fixture on x64 and x86, MediaPortal.xml AutoActivate set
  to the next minute logs `Shutdown Timer set to 1 minutes!`, then `Main:
  Exiting` for a clean shutdown, with one wrong-thread LoadSkin log error from
  its own timer dialog worker; UpdateControl Windows Update Agent fixture on
  x64 and x86, Start() runs the asynchronous COM search and logs `2 update(s)
  available (count=2)` in both clean clients; WorldNews local-HTTP RSS fixture
  on x64 and x86, serves `audit/fixtures/WorldNews/news.xml` (3 items) and logs
  `WorldNews: loaded 3 item(s), 0 error(s), merge=True, activeFeed=-1` with all
  three headlines rendered; CallerId YAC listener fixture on x64 and x86, sends
  `@CALLYAC FixtureCaller~(425) 555-1212` to 127.0.0.1:10629 and logs the
  INCOMING CALL banner, `Name: YAC FixtureCaller (wa)` and
  `Call from (425) 555-1212`; MyPipes window key fixture on x64 and x86,
  ENTER starts a level-1 3x2 pipe grid and a second ENTER rotates the selected
  pipe; `data/MyPipes.xml` (flushed on clean WM_CLOSE exit) stores level=1,
  status=1 (Running), moves=1 and six pipe states, screenshots show Level 1,
  Moves 1/5; WorldClock 2.0.2 window key fixture on x64 and x86, RIGHT switches
  to profile World (activeProfile 1) and ENTER toggles ShowSeconds off;
  `data/MediaPortal.xml` (flushed on clean WM_CLOSE exit) has activeProfile=1
  and the base64 profiles payload decodes to `<Name>World</Name>` and
  `<ShowSeconds>false</ShowSeconds>`, screenshots show the World profile;
  WorldPlaces 2.1.7 fixture on x64 and x86, manual WorldPlaces `webcams` JSON
  with two local fixture images logs `loaded 2 webcam(s), 0 error(s),
  source=manual` and `facade items=2 layout=SmallIcons`, screenshots show both
  fixture tiles and the selected preview; WorldWeather 1.3.1.999 fixture on
  x64 and x86, `data/WorldWeather.xml` with one location FixtureCity
  (52.52/13.41, Open-Meteo) logs `WorldWeather: Init` (locations=1), the timer
  refresh logs `fetching weather for FixtureCity (52,52, 13,41) from
  Open-Meteo` and `published FixtureCity (Open-Meteo): 8°C, Overcast, wind
  6 km/h, pressure 1014 hPa, humidity 85%, icon 26; hours=16 days=7`, and keys
  RIGHT/RIGHT/DOWN log `view -> Image`, `view -> Astronomy` and
  `condition view -> Graphic`; Frustration window key fixture on x64 and x86,
  DOWN x3 focuses Player 3, ENTER opens the player menu, DOWN/DOWN selects
  Computer and ENTER saves it; `data/MediaPortal.xml` has Player1Type=1 and
  Player3Type=2; Translator window key fixture on x64 and x86, DOWN x2 focuses
  the source-language selectbutton, RIGHT switches Englisch -> Deutsch and
  auto-confirms (DictCC#SourceLang=Deutsch), DOWN focuses the target-language
  selectbutton and RIGHT switches Deutsch -> Englisch (DictCC#TargetLang=
  Englisch); `data/MediaPortal.xml` flushed on clean WM_CLOSE exit contains
  both entries; ShowTimes 1.5.7 fixture on x64 and x86, seeded ScheduleStore
  disk cache (fixture JSON, TEMP redirected to the work dir) and DefaultWideHD
  skin log `using disk cache for Fixture - Fixture Cinema` and `2 entries,
  error=`, screenshots show 2 Filmeinträge and details 2D: 14:00, 17:30;
  the 6 DefaultWideHD videoOverlay/musicOverlay type errors also occur in a
  stock audit-base DefaultWideHD run without the plugin; MailTip 2.1.0 fixture
  on x64 and x86, a local mock POP3 server (127.0.0.1:11099, 3 messages) is
  read by the mailbox worker and logs `MailTip: loaded 3 message(s) from
  127.0.0.1`, screenshots show Fixture Mail One/Two/Three; MyMenu hotkey menu
  fixture on x64 and x86, `data/myMenu.xml` holds a root showMenu action
  KeyChar=77 (M) with one child executeCommand (cmd.exe /C echo
  mymenu-ok>{work}\mymenu_marker.txt), key M routes
  MyMenu.MyMenu:5678->GUIDialogMenu:2012, ENTER runs the child and writes
  `mymenu_marker.txt` with `mymenu-ok`, screenshots show the Fixture Menu
  dialog with `1 Fixture Command`; AndroidRemote listener fixture on x64 and
  x86, section android server=127.0.0.1 port=18200, GET /info returns XML
  `<Info><ServerVersion>0.2.4.0</ServerVersion><ComputerName>GEREON-PC
  </ComputerName></Info>` captured by the runner; GUIWikipedia local
  MediaWiki Special:Export fixture on x64 and x86, section English URL
  http://127.0.0.1:8766/wiki/Special:Export/, ENTER on Search opens
  stdKeyboard 1002, typed FIXTURE is confirmed with Done, the log shows the
  URL/download/parse lines and the screenshot shows the fixture article
  text; mp-transmission local Transmission RPC fixture on x64 and x86, mock
  session-stats/torrent-get replies with CSRF handshake, timer-populated list
  gets ENTER and opens details window 56348 showing Fixture Torrent One;
  Connect4 window key fixture on x64 and x86, ENTER starts New Game, RIGHT
  focuses column 2 and ENTER drops, screenshot pixel assertions verify the
  yellow Player 1 disc bottom row column 2 and the red computer disc bottom
  row column 4, screenshots show Runde: 1 and Spieler 1; the packaged Titan
  XML keeps old Blue3 font names font16/font12 and unresolved #header.label
  — cosmetic skin follow-up; Yahtzee window key fixture on x64 and x86,
  DOWN x4 + ENTER rolls the dice (x64 1,4,3,3,5; x86 1,6,4,2,2), Wurf 2 von 3,
  DOWN + ENTER opens GUIDialogText 7900 with the computed hint (Beste
  Kombination/Berechneter Endwert); #header.label unresolved — cosmetic
  skin follow-up; mpNZB local SABnzbd API fixture on x64 and x86, mock serves
  version 4.3.2, qstatus, queue (Fixture.Job.One/Two) and history
  (Fixture.History.One Completed, Two Failed), LEFT + DOWN x4 + ENTER on History
  loads the history list, screenshots show History Loaded and the queue stats;
  VeraControl local Vera Luup HTTP fixture on x64 and x86, mock serves lu_sdata
  (Fixture Living/Bedroom rooms, Fixture Lamp/Dimmer/Temp devices) and
  lu_action, window 1972 DOWN selects Fixture Living, RIGHT/DOWN selects
  Fixture Lamp, ENTER opens device dialog 1973, LEFT + ENTER sends SetTarget
  newTargetValue=0 for DeviceNum=10, screenshots show the dialog with Off/On;
  VolumeControl 1.0.2 volprobe fixture on x64 and x86, endpoint preset 40% unmuted,
  window 3362 keys UP + UP + RIGHT + ENTER reach the plugin after the 1.0.2
  GetFocusControlId fix and the readback is level=62 muted=yes (1.0.1 stopped at
  the first key); BingImage 1.0.6 live Bing feed fixture on x64 and x86, key r
  (ACTION_RECORD via WM_KEYDOWN keymap) archives image 1/8, archive folder holds
  <startdate>_de-DE.jpg and <startdate>_de-DE.txt and the metadata text checks out;
  APODPlugin 1.0.7.3 live NASA feed fixture on x64 and x86 with new Titan skin, key
  LEFT advances to the next APOD entry, temp dir holds apod0.jpg/apod1.jpg, screenshot
  shows the Geminids title over the image); AxisCameras 1.1.3.0 fixture on x64 and x86,
  data/AxisCameras.xml with camera Fixture Cam (127.0.0.1:19548), window 9548 lists
  Cameras: 1, ENTER starts PlayLiveVideo and logs the axrtsp URL (DShow error dialog
  closed with ESC)); FritzBox 1.0.0.0 call monitor fixture on x64 and x86 (mock on
  127.0.0.1:11012 sends a RING for caller 01701234567 after window init, notification
  dialog shows the number; language folder mismatch in the old package leaves a
  [missing label] heading); VoiceMemo 1.0.1 voice-memo list fixture on x64 and x86
  (USERPROFILE redirected so MyMusic resolves in the work dir, two fixture WAVs copied,
  window 3363 selects the newer FixtureMemo.wav, DELETE opens the yes/no dialog and ENTER
  deletes the file; FixtureKeep.wav remains and the screenshot shows the Deleted status); MessagePlugin 1.0.5.0 WM_APP bridge fixture on x64 and x86
  (runner manifest `messages` posts WM_APP 32768 / WParam 24 / LParam 73, mapped button My Pictures -> WINDOW 2;
  plugin logs the default mapping load and MP switches to Pictures); RadioTime 0.7.0.999 live OPML fixture on x64 and x86
  (window 25650 loads the RadioTime OPML index on OnPageLoad and renders 8 top-level categories in Titan,
  ENTER on By Language loads the live language list with 92 Objects, log shows the page loading line); HTPCInfo 2.0.12.999 live system dashboard fixture on x64 and x86
  (section HTPCInfo in MediaPortal.xml, window 7972 logs the language loader and key RIGHT cycles
  to Details and saves sectionView=Details in MediaPortal.xml, screenshots show the rendered view); SleepControl 1.0.2 timer fixture on x64 and x86
  (section SleepControl action=Shutdown, window 3360, ENTER logs the 15 minute timer start and KEYR cancels it); Apollo 1.2.0.0 skin plugin fixture on x64 and x86
  (skin name Apollo, FixtureTile.png added, plugin logs the tile-list init, PluginDefines.xml gains FixtureTile and Stop writes ApolloSettingsBak.xml); PowerControl 1.0.1 power-menu fixture on x64 and x86
  (window 3361 action list, DOWN selects Hibernate, ENTER opens GUIDialogYesNo:100 and ESC cancels without executing),
  ShortCuter 2.1.3.1 keyboard-shortcut fixture on x64 and x86
  (data/ShortCuter.xml defines one F12 shortcut to WindowID 2, runner sends a real F12 via keybd_event,
  log shows Go to shortcut destination + GUIPictures init; package 2.1.3.1 fixes the x64 RAWINPUT layout),
  Ares 1.4.0.999 process-plugin fixture on x64 and x86
  (skin name Ares, AresPlugin.Start() rewrites the PluginDefines.xml #PluginTileList define with the package tile names, writes data/log/AresPlugin.log and Stop() backs up SkinSettings.xml to data/AresSettingsBak.xml),
  MyPrograms 1.0.2.0 launcher fixture on x64 and x86
  (ProgramDatabaseV4.db3 lists FixtureApp in window 3 on the shipped Titan skin, RIGHT+ENTER launches cmd.exe and writes myprograms_marker.txt with myprograms-ok; DefaultWideHD skin run also passes P2+P3),
  MyMPlayer external-player fixture on x64 and x86
  (plugins MPlayer=yes, mplayerPath points at the FixtureMPlayer.exe stub, MPlayer_GUIPlugin.xml share holds FixtureClip.avi; ENTER+DOWN+ENTER plays it, log shows MPlayer: All Arguments: ... FixtureClip.avi, mymplayer_marker.txt contains FixtureClip.avi),
  ScreenControl 1.0.3 display-mode fixture on x64 and x86
  (window 3359, OnPageLoad logs the enumerated mode count and current mode, KEYR runs the Windows-default reset
  and logs the result; apply path not exercised because it changes the host display resolution),
  EpgCleaner 1.0.3.999 TV Server fixture on the cloned test database via the runtime-tv-server harness
  (ImportEpgPrograms event deletes 1 orphan schedule, 1 orphan program and 2765 old programs, keeps the future
  and recent rows, persists EpgCleaner_LastRun; second run removes 0 rows; x86 n/a),
  ComSkipMonitored 1.0.2.999 TV Server fixture on the cloned test database via the runtime-tv-server harness
  (RecordingEnded event queues HERMES_COMSKIP_REC and runs the comskip test double on the fixture .ts, writes
  hermes_fixture.txt and empties the queue; second run queues nothing; x86 n/a),
  TsBufferExtractor 0.6.2.999 TV Server fixture on the runtime-tv-server harness
  (Start() opens the remoting HttpChannel on port 9998, tsbufclient.exe calls ManualRecordingStarted("FixtureUser") successfully, host Start/Stop clean, port closed after Stop; x86 n/a),
  TvWishList 1.4.6.999 TV Server fixture on the cloned test database via the runtime-tv-server harness
  (wish Fixture Wish matches the inserted EPG program HERMES_WISH_SHOW, one schedule row created, scheduled message persisted, second pass already scheduled; x86 n/a),
  ListeningTo 0.5.0.0 process-plugin fixture on x64 and x86
  (FixturePlay.dll starts playback of FixtureSong.mp3 through g_Player.Play(path, MediaType.Music) on the MPMain thread, log shows GetMusicInfo and the serialized PlayingInfo XML with the fixture tags, and the mock TCP listener on 127.0.0.1:3000 captures the UTF-16 PlayingInfo XML plus the clearing message at playback end),
  TVMovie++ 1.7.0.90 TV Server fixture on the cloned test database via the runtime-tv-server harness
  (ClickFinder fixture mdb read through the packaged 32-bit Jet helper, HERMES_FIXTURE_SHOW inserted for
  channel 2 with extended description/ratings/classification, import timer 180 s, insert-thread cleanup 60 s;
  host CommonLogger hook and System.Threading.Tasks.Extensions binding redirect added; x86 n/a),
  TVServerKodi 1.25.0.143 TV Server fixture on the cloned test database via the runtime-tv-server harness
  (official package, TCP protocol on 127.0.0.1:9596, Kodi PVR / XBMC PVR / legacy TVServerXBMC sessions, 51/51
  assertions: 38 handlers, GetVersion, GetChannelCount 20, channel lists, GetEPG with HERMES_KODI_SHOW, recording
  and schedule counts, GetCardSettings, user name round trip, rejected unknown protocol; commands reaching the
  production TV Service via TvControl.RemoteControl not sent; controller proxy GetAssemblyVersion added; x86 n/a),
  MyShares 0.1.1.0 process-plugin fixture on x64 and x86
  (data/MyShares.xml lists an existing fixture folder as Pictures share plus a stale missing folder; logs show Start/LoadSettings/adding new share/worker/Stop, and SaveKnownShares rewrites the XML keeping the fixture share and dropping the stale entry),
  MyFilms 6.1.3.0 config/catalog fixture on x64 and x86 (data/MyFilms.xml config Fixture with CatalogType 0 and AntCatalog pointing at data/MyFilmsCatalog.xml, PreCaching=yes; catalog built by MyFilmsCatalogBuilder.exe from the plugin dataset classes with one movie Fixture Movie (2026), Director Fixture Director, Category Drama, Country Germany, Length 120, Rating 8; skin DefaultWideHD because stock 1.39 DefaultWideHD ships MyFilms.xml while Titan has none and the package ships no skin files; both clients log Window: MyFilmsPlugin.MyFilmsGUI.MyFilms init and MyFilms.log InitConfigPreload() finished preloading Config Fixture and DB, LoadMyFilmsFromDisk(), and the screenshots show the rendered MyFilms window with Fixture Movie (2026), rating 8,0/10, Year 2026, Runtime 120 min, Category Drama, Director Fixture Director, Country Germany, Length 120 and description; P2+P3 pass x64+x86),
  MyLyrics v2.2.2.311 lyrics-database fixture on x64 and x86 (seeded LyricsDatabaseV2.db/LyricsMarkedDatabaseV2.db built by FixtureLyricsDb.exe against the packaged LyricsEngine.dll, skin DefaultWideHD because stock 1.39 DefaultWideHD ships myLyrics.xml while Titan has none; FixturePlay.dll plays FixtureSong.mp3, MyLyrics resolves the lyric from the database and publishes #Play.Current.Lyrics=Fixture lyric line one, FixtureLyricsProp.dll logs the #Play.Current.* properties, screenshots show the rendered My Lyrics screen with both fixture lyric lines; P2 corrected from the earlier Titan run that only showed the No lyric database found dialog),
  AtmoLight 1.18.6.999 Hyperion TCP mock fixture on x64 and x86 (mock_hyperion.py listens on 127.0.0.2/127.0.0.1:19445 and records the raw Hyperion frames - 4-byte length + protobuf HyperionRequest - which hyperion_check.py decodes; MediaPortal.xml section atmolight enables only the Hyperion target with hyperionIP 127.0.0.2, port 19445, hyperionReconnectAttempts 0, hyperionPriority 1, hyperionStaticColorPriority 7, effectMenu StaticColor and RGB 10/20/30; both clients log AtmoLight: Version 1.18.6.999, HyperionHandler - Initialising/Connected, Changing AtmoLight effect to: StaticColor and Plugin Stopped.; the mock captured 1 connection with 11 frames (160 bytes): CLEAR priority 1, COLOR rgb 10,20,30 priority 7 duration -1 twice, then CLEAR priority 7/1 and COLOR rgb 0,0,0 duration 1000 requests on Stop(); captures in audit/runs/atmolight-{x64,x86}.hyperion.jsonl; x64 log errors 2, x86 4: the plugin's HyperionHostnameCheckResolve logs "Error while checking IP for hostname string" / "Der angegebene Host ist unbekannt" for 127.0.0.2 (no PTR record) before it connects, x86 adds baseline FilterChecker/SQLiteClient),
  SubtitleDownloader 3.2.0.999 library runtime fixture on x64 and x86 (RuntimeTest_x64.exe/RuntimeTest_x86.exe from the repo tools/RuntimeTest.cs load the installed %Base%\SubtitleDownloader.dll, list the five providers, TvSubtitles episode search returns 2 results and SaveSubtitle downloads a 21326-byte .srt; other providers fail on their public sites with 403/renamed/unreachable, unchanged upstream; output in audit/runs/subtitledownloader-{x64,x86}.runtimetest.txt),
  ClickfinderProgramGuide 1.6.4.1004 TV-database fixture on x64 and x86: audit/fixtures/ClickfinderProgramGuide/setup_db.py clones mptvdb_hermes_test (tvdb_clone.exe), inserts HERMES_CPG_TIPP (channel 2 Studio One HD, 20:30, TVMovieBewertung 4) and HERMES_CPG_HIGHLIGHT (22:15, TVMovieBewertung 6) program/TvMovieProgram rows and sets TvMovieEnabled=true, ClickfinderDataAvailable=true, ClickfinderDatabasePath to the fixture clickfinder.mdb, TvMovieLastUpdate yesterday 16:00, ClickfinderStartGui=Highlights, overlays off; both clean clients connect to the test database with Gentle.config, log StartGuiWindow init then HighlightsGuiWindow init and the 1952x1148 screenshots show Movie Highlights HERMES_CPG_TIPP (Studio One HD, Spielfilm (2026), Fixture Kurzkritik ****, 20:30, 4 stars) and weitere Highlights HERMES_CPG_HIGHLIGHT (22:15); the plugin log (hardcoded %ProgramData%\Team MediaPortal\MediaPortal\log\ClickfinderProgramGuide.log, archived as audit/runs/clickfinderprogramguide-{x64,x86}.pluginlog) reports 1 Movie Highlights loaded from Database, TagesTipp added to Listcontrol and 1 Highlights loaded/added to Listcontrol; x64 log errors 0, x86 2 baseline (FilterChecker/SQLiteClient),
  DVDArt Plugin 1.0.5.999 process-plugin fixture on x64 and x86: x86 PASS (DVDArt_Plugin.xml settings enable the background scraper with delay 0, missing scan disabled and future lastrun; dvdart.db3 holds processed_movies tt1000001 and a minimal movingpictures.db3 movie_info row with the same IMDb id, so the importer loads the movie list and logs 'No new movies found for import' without a network download; FixtureDumpProps.dll dumps all ten #MovingPictures.* / #TVSeries.* / #Music.* / #Person.Thumb skin properties pointing at the thumbs subfolders; x86 log errors 2 baseline only), x64 FAIL (the plugin worker dies in DVDArt_Common.Initialize -> readMovingPicturesDB with System.IO.FileLoadException for System.Data.SQLite 1.0.118.0, HRESULT 0x80131040, because the clean MP 1.39 x64 installation loads System.Data.SQLite 1.0.117.0 from its base folder; only the first log line appears, all properties stay empty; needs a per-arch rebuild against 1.0.117.0);
  16 blocked and 0 fail; P4 PASS for all 82 (full-install clients audit-full-x64/x86 built from the clean bases with all 82 P3-pass packages (incl. MusicInfoHandler 2.0.0.4, WifiRemote 0.8.5.2026, LatestMediaHandler 2.5.0.2026), 0 install errors; Basic Home renders on all 10 selectable skin roots Apollo, Ares, Avallanche, Avalon, Backdrop, DefaultWideHD, mustayaluca, StreamedMP, Titan, Xtreme on x64+x86; 20 screenshots 1952x1148 audit/p4/; baseline log errors x64 5 / x86 6 plus WifiRemote 4 and DefaultWideHD stock overlay errors; MovingPictures 1.9.0.1 Titan references.xml overwrite fixed in 1.9.0.2) and 16 blocked for the rest.
  Hardware/external services stay explicitly marked instead of being counted as
  passed.

## Status meanings

- `pass`: the stage was executed and verified on x64 and x86 (for P2: log token + full screenshot).
- `n/a`: stage not applicable (process plugin, overlays, standalone tool, skin/resource package).
- `blocked`: stage cannot be executed in the current clean test environment; reason is recorded in the manifest (`evidence`), never counted as pass.
- P3/P4 are `blocked` for packages without a functional fixture or integration run; P0-fail packages block P1-P4.

## Known baseline-only errors

The clean 1.39 baseline itself logs two harmless messages that the runner ignores:
`TexturePacker: Cleanup ... cache\Titan` (first start, cache missing) and
`Error initializing window:MediaPortal.GUI.RSS.GUIRSSFeed` (empty RSS feed list).
Native DLLs in `Plugins\process` such as `SQLite.Interop.dll` are scanned by
PluginManager with an informational `BadImageFormatException`; the runner and
smoke gate ignore that native scan for the matching file.
