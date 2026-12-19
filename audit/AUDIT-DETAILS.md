# MediaPortal 1.39 Port Audit - Closure Status

Date: 2026-12-19 (initial closure 2026-12-18)

## Verdict

The evidence audit records no packages left in an unclassified limbo state; every
stage is decided as pass, fail, blocked, n/a or pending with the reason stored in
the manifests. This is a status/evidence snapshot, not a claim that every plugin
is functionally complete.

- P0: 81 PASS, 17 FAIL. The 17 FAIL entries cannot be installed standalone on the
  clean 1.39 x64/x86 baseline because of missing optional plugin or library
  dependencies (version/architecture variants included). They are documented in
  `p0_repair_plan.md` and deferred to package/dependency work.
- P1: 84 PASS (x64+x86), 4 n/a, 10 blocked by P0. Avallanche 1.6.1.0 added 2026-12-19: P1 PASS x64+x86 (2131 files installed, bundled AvallancheEditor.dll 1.4.0.0 loads and starts; x64 log errors 0, x86 1 baseline FilterChecker TsReader.ax), P2 n/a (process plugin, no GUI window), P3+P4 PASS; P0 stays fail on the kept editor component's legacy optional assembly references.
- P2: 49 PASS (x64+x86, log token plus full 1952x1148 screenshot), 39 n/a, 10 blocked (10 P0-blocked; Avallanche is a skin package with a bundled process plugin and has no GUI window, P2 n/a; the skin render is covered by its P3 fixture; ClickfinderProgramGuide P2 resolved 2026-12-19 with a seeded TV test database fixture (Clickfinder settings, HERMES_CPG_TIPP/HIGHLIGHT program rows, Gentle.config on mptvdb_hermes_test) rendering the Highlights window on Titan x64+x86; WiFiManager external/configuration case; MyFilms P2 resolved 2026-12-19 with a configuration/catalog fixture on stock DefaultWideHD skin: window 7986 renders Fixture Movie (2026), P2+P3 pass x64+x86; SubCentral P2 resolved
  in 1.2.9.999: Titan 1920x1080 skin files added, window 84623 renders on Titan x64+x86;
  includes WiFiManager, whose clean-client window init stops before rendering and
  whose earlier token-only pass was withdrawn; MyPrograms P2 resolved in 1.0.2.0:
  the earlier pass armed ID 1206 = ProgramInfo dialog GUIFileInfo and showed a
  missing DialogFileInfo.xml error page, the real main window ID 3 then threw
  NullReferenceException in OnPageLoad/Render on clean Titan because stock 1.39
  skins and the package shipped no 1.39 skin files — 1.0.2.0 ships 1920x1080
  myprograms.xml and DialogFileInfo.xml for Titan and DefaultWideHD and binds the
  base view handler (P2 pass x64+x86); MyMPlayer P2 resolved 2026-12-18: the plugin aborts GUI_MSG_WINDOW_INIT with a GUIDialogOK while MediaPortal.xml plugins MPlayer is false, which hid the window init in earlier trials; with MPlayer=yes and the external-player config fixture the window renders on the shipped Titan skin (P2 pass x64+x86); and MyHexxagon, whose package ships skin/Blue3 and skin/Blue3wide only while
  the 1.39 baselines have DefaultWideHD and Titan; both archived screenshots
  show `Missing or invalid file: ...\data\skin\Titan\MyHexxagon.xml`, so the
  earlier token-only pass was withdrawn; resolved in MyHexxagon 0.4.2.0 with new 1920x1080 Titan and DefaultWideHD skin files: P2 pass x64+x86); AudioSwitcher P2 corrected to n/a 2026-12-18: the plugin declares GUIWindow.GetID 16200 but Init() returns true without loading a skin, so it is a background remote-key plugin whose UI is the standard GUIDialogMenu 2012; the dialog flow is covered by the P3 fixture); Xtreme P2 pass 2026-12-18: the bundled SkinInfo window 7982 (MediaPortal.Plugins.mySkinInfo.GUISkinInfo) loads the package skin Xtreme/SkinInfo.xml and renders the Skin Info window on x64+x86); MPEIPlugin P2 corrected 2026-12-18: the earlier token-only pass was recorded on skin Titan, where neither Titan nor the package provides myextensions2.xml, so OnPageLoad threw NullReferenceException at btnSortBy and the window stayed empty (visible in the old x86 run log); the package installs skin files for Default/DefaultWide/DefaultWideHD only, MP 1.39 DefaultWideHD ships myextensions2.xml/myextensions2info.xml, and on that skin the window renders and the info page opens (P2+P3 pass x64+x86; Titan skin fallback recorded as follow-up, resolved in 1.6.0.15 with Titan skin files, P2+P3 re-verified on skin Titan x64+x86).
- P3: 80 PASS (MusicInfoHandler 2.0.0.4: fixture audit/fixtures/MusicInfoHandler (MusicDatabaseV14.db3 with artist Fixture Artist, albumartist Fixture AlbumArtist and track Fixture Album / Fixture Track, empty artistinfo/albuminfo) on x64+x86: background WebLookup threads and the GUI lookup are exercised (MusicInfoHandler: Starting, Processing Artist/Album, AllmusicScraper. Searching-Artist: Fixture Artist, Lookups complete; window 1599 keys ENTER/DOWN/ENTER -> Looking up Artist: Fixture Artist, GUIDialogProgress 101, Unable to get artist details, GUIDialogOK 2002; screenshots show the Missing Artists list with Fixture Artist and the "No artists found!" dialog; www.allmusic.com answers HTTP 403 to the scraper today, so the online lookup cannot succeed; x64 log errors 0, x86 1 baseline FilterChecker TsReader.ax); MusicBrainzRating 1.2.0.0: fixture audit/fixtures/MusicBrainzRating on x64+x86 (FixtureMbSong.mp3 with ID3v2 MusicBrainz Track ID 11111111-2222-3333-4444-555555555555, FixtureMbPlay.dll test process plugin activates My Music Playing Now 510, plays the fixture via g_Player.Play(Music), dispatches REMOTE_3 and lets the track end); both clean clients log Settings.Load(), GetMusicBrainzTrackID for the fixture mp3 with TrackID found, BASS playback started and the SubmitRating POST reaching MusicBrainz (MusicBrainzService.Post stack trace, HTTP 403 from the retired WS/1 endpoint); x64 log errors 1 (403 POST), x86 2 (plus baseline FilterChecker TsReader.ax); documented plugin finding: the POPM file write is skipped by the plugin's own g_Player.Playing guard during the 1.39 stop sequence; Avallanche 1.6.1.0: skin package fixture on x64+x86, 2131 files installed, both clean clients log `Main: Skin is Avallanche using theme Skin default`, `Window: WindowPlugins.home.GUIBasicHome init` and Main: Exiting, 0 `SKIN: Missing`, 1952x1148 Basic Home screenshots; x64 log errors 0, x86 1 baseline; FileExplorer 1.7.0.999: P3 fixture on x64+x86 with audit/fixtures/FileExplorer (config template Trashbin=no and default folder {work}\fixture_fe, fixture folder with FixtureDoc.txt and ZZ_FixtureKeep.txt): keys select FixtureDoc.txt, open the Menu left context menu, choose Delete and confirm both GUIDialogYesNo prompts; FixtureDoc.txt is deleted permanently while ZZ_FixtureKeep.txt remains with its content; final 1952x1148 screenshots show both panes listing only ZZ_FixtureKeep.txt, log errors x64 0 / x86 1 baseline; ClickfinderProgramGuide 1.6.4.1004: seeded TV test database fixture on x64+x86 (two program/TvMovieProgram rows HERMES_CPG_TIPP/HIGHLIGHT, Clickfinder settings, Gentle.config on mptvdb_hermes_test); both clients log StartGuiWindow init then HighlightsGuiWindow init and render the Highlights window on Titan with Movie Highlights HERMES_CPG_TIPP and weitere Highlights HERMES_CPG_HIGHLIGHT; plugin log reports 1 Movie Highlights loaded from Database, TagesTipp added to Listcontrol and 1 Highlights loaded/added to Listcontrol; x64 log errors 0, x86 2 baseline; AtmoLight Hyperion TCP mock fixture on x64+x86: MediaPortal.xml section atmolight enables only the Hyperion target at the local mock 127.0.0.2:19445 (effectMenu StaticColor, RGB 10/20/30, priority 1, static color priority 7); both clean clients log Version 1.18.6.999, HyperionHandler Initialising/Connected, Changing AtmoLight effect to: StaticColor and Plugin Stopped.; mock_hyperion.py captured 11 protobuf frames (CLEAR priority 1, COLOR rgb 10,20,30 priority 7 twice, exit CLEAR/COLOR requests), captures in audit/runs/atmolight-{x64,x86}.hyperion.jsonl; x64 log errors 2 (plugin resolve of 127.0.0.2 without PTR), x86 4 incl. FilterChecker/SQLiteClient; MPCleaner: Pictures thumb-cleanup fixture executed x64+x86, orphan
  thumb deleted, log counter 41 in both runs; MultiShortcut: OnPageLoad program
  launch fixture executed x64+x86, marker file written and content verified;
  MyAlarm: enabled alarm fixture executed x64+x86, scheduler logged the alarm
  firing and routed to the snooze dialog — MyAlarm itself logs one wrong-thread
  LoadSkin error from its background dialog worker; MediaTip: library-scan
  fixture executed x64+x86, exact counts logged `1 song(s), 1 video(s),
  2 picture(s), 4110 bytes`; NetworkDriveReconnector: startup reconnect fixture
  executed x64+x86, configured missing SMB share logged the WNetAddConnection2
  failure error 67 in both clients — negative path only; OneButtonMusic: startup
  autoplay folder fixture executed x64+x86, logs `AutoPlay on startup.` and
  `Added 2 songs from folder <path>` with the non-music file ignored;
  MyVideoImporter: movie-share scan fixture executed x64+x86, logs the folder
  scan and queues FixtureMovie.mkv — IMDB lookup error noted, see below;
  MyEmulators: SQLite emulator/ROM fixture executed x64+x86, window ENTER/DOWN/
  ENTER launches the configured emulator with the fixture ROM path and writes
  the marker file; MPSync: folder-synchronization fixture executed x64+x86,
  nested poster/cover propagate from fixture_sync_client to fixture_sync_server
  with matching content; Backdrop: DayNight startup fixture executed x64+x86,
  data/DayNight.xml (mode Day) loads settings and logs
  `DayNight: Titan:False:day:night` — unsupported-skin negative path only;
  MySleepTimer 2.0.3.0: timer fixture executed x64+x86, AutoActivate fires at
  the configured minute and logs `Shutdown Timer set to 1 minutes!`, then the
  timer fires, logs `Main: Exiting` and MediaPortal shuts down cleanly — the
  plugin's own timer dialog worker logs one wrong-thread LoadSkin error),
  UpdateControl 1.9.1.999: Windows Update Agent search fixture executed
  x64+x86, logs `UpdateControl: 2 update(s) available (count=2)` in both
  clean clients; WorldNews 2.1.2: local HTTP RSS fixture executed x64+x86,
  logs `WorldNews: loaded 3 item(s), 0 error(s), merge=True, activeFeed=-1`
  and renders all three fixture headlines; CallerId: local YAC TCP fixture
  executed x64+x86, listener receives `@CALLYAC FixtureCaller~(425) 555-1212`
  on port 10629 and logs the INCOMING CALL banner, `Name: YAC FixtureCaller
  (wa)` (area-code table) and `Call from (425) 555-1212`; MyPipes: window key
  fixture executed x64+x86, ENTER starts a level-1 3x2 pipe grid and a second
  ENTER rotates the selected pipe; data/MyPipes.xml (flushed on clean WM_CLOSE
  exit) stores level=1, status=1 (Running), moves=1 and the six pipe states;
  screenshots show Level 1, Moves 1/5 and the 3x2 board; WorldClock 2.0.2:
  window key fixture executed x64+x86, no pre-seeded settings so Load() creates
  default profiles Home (0) and World (1); RIGHT selects profile World
  (activeProfile 1, saved via MPSettings) and ENTER toggles ShowSeconds on that
  profile from true to false; data/MediaPortal.xml (flushed on clean WM_CLOSE
  exit) has activeProfile=1 and the base64 profiles payload decodes to
  `<Name>World</Name>` and `<ShowSeconds>false</ShowSeconds>`; screenshots
  show the World profile with featured Berlin and six secondary clocks;
  WorldPlaces 2.1.7: webcam fixture executed x64+x86, MediaPortal.xml section
  WorldPlaces carries the manual `webcams` JSON with two entries whose
  ImageUrl are cwd-relative local fixture images (showMap=no, jsonEndpoint
  empty, refreshSeconds=0); opening window 7981 logs `loaded 2 webcam(s),
  0 error(s), source=manual`, `facade items=2 layout=SmallIcons` and `focus
  moved to facade 50 after first load (2 items, SmallIcons)`; screenshots show
  2 Webcams, both fixture tiles and the selected preview FIXTURE WEBCAM ONE
  with Fixture One metadata; WorldWeather 1.3.1.999: weather fixture executed
  x64+x86, data/WorldWeather.xml configures one location FixtureCity at
  52.52/13.41 (Open-Meteo); the 2 s timer refresh logs `WorldWeather: fetching
  weather for FixtureCity (52,52, 13,41) from Open-Meteo` and `WorldWeather:
  published FixtureCity (Open-Meteo): 8°C, Overcast, wind 6 km/h, pressure
  1014 hPa, humidity 85%, icon 26; hours=16 days=7`; keys RIGHT/RIGHT/DOWN
  log `WorldWeather: view -> Image`, `WorldWeather: view -> Astronomy` and
  `WorldWeather: condition view -> Graphic`; Frustration: window key fixture
  executed x64+x86, DOWN x3 focuses Player 3, ENTER opens the player menu
  (GUIDialogMenu 2012), DOWN/DOWN selects Computer and ENTER applies and saves
  it; data/MediaPortal.xml after clean WM_CLOSE exit has Player1Type=1,
  Player2Type=2 and Player3Type=2 (default 0); screenshots show 3:
  Yellow/Computer highlighted; Translator: window 4756 key fixture executed
  x64+x86, DOWN x2 focuses source-language selectbutton, RIGHT switches
  Englisch -> Deutsch (auto-confirm saves DictCC#SourceLang=Deutsch), DOWN
  focuses target-language selectbutton, RIGHT switches Deutsch -> Englisch
  (saves DictCC#TargetLang=Englisch); data/MediaPortal.xml flushed on clean
  WM_CLOSE exit contains both entries, screenshots show from=Deutsch and
  to=Englisch; ShowTimes 1.5.7: fixture with seeded ScheduleStore disk cache
  (fixture JSON in audit/fixtures/ShowTimes/cache, TEMP/TMP redirected to
  {work}\temp) and package skin DefaultWideHD executed x64+x86, logs
  `ShowTimes: using disk cache for Fixture - Fixture Cinema` and
  `ShowTimes: 2 entries, error=`, screenshots show 2 Filmeinträge, both
  fixture movies and details 2D: 14:00, 17:30; the 6 DefaultWideHD
  videoOverlay/musicOverlay type errors also appear in a stock
  audit-base-x64 DefaultWideHD run with built-in Settings window 4 and no
  plugin; MailTip 2.1.0: local mock POP3 server fixture (127.0.0.1:11099,
  3 messages) executed x64+x86, the mailbox worker logs
  `MailTip: loaded 3 message(s) from 127.0.0.1` and screenshots show
  Fixture Mail One/Two/Three with the selected body; MyMenu: hotkey menu
  fixture executed x64+x86, data/myMenu.xml holds a root showMenu action
  KeyChar=77 (M) with one child executeCommand (cmd.exe /C echo
  mymenu-ok>{work}\mymenu_marker.txt), key M opens GUIDialogMenu 2012 from
  window 5678, ENTER runs the child and writes mymenu_marker.txt with
  mymenu-ok; screenshots show the Fixture Menu dialog with 1 Fixture Command;
  AndroidRemote: built-in HTTP listener fixture on section android
  server=127.0.0.1 port=18200, Start/controller log lines verified and
  GET /info returns the XML reply `<Info><ServerVersion>0.2.4.0</ServerVersion>
  <ComputerName>GEREON-PC</ComputerName></Info>` captured by the runner;
  GUIWikipedia 1.39.0.6: local MediaWiki Special:Export fixture (wikipedia.xml
  section English URL http://127.0.0.1:8766/wiki/Special:Export/,
  audit/fixtures/GUIWikipedia/wiki_server.py) executed x64+x86, ENTER on the
  focused Search button opens the stdKeyboard dialog, typed FIXTURE is
  confirmed with the selected Done key, and the plugin logs the URL,
  download and parse lines while the screenshot shows the fixture article
  text; mp-transmission: local Transmission RPC mock (127.0.0.1:19091,
  session-stats/torrent-get with 409 session handshake) executed x64+x86,
  the timer-populated torrent list gets ENTER and opens details window 56348
  with Fixture Torrent One details; Connect4: key fixture drives window
  22031969 (ENTER starts New Game, RIGHT focuses column 2, ENTER drops),
  screenshot pixel assertions verify the yellow Player 1 disc in bottom row
  column 2 and the red computer disc in bottom row column 4, and the
  screenshots show Runde: 1 and Spieler 1; the bundled Titan XML copy keeps
  old Blue3 font names font16/font12 (fallback warnings) and #header.label
  is unresolved — cosmetic skin follow-up; Yahtzee: window 22031923 key
  fixture rolls the dice (DOWN x4, ENTER) and opens the computed hint
  dialog (DOWN, ENTER; GUIDialogText 7900), screenshots show rolled dice,
  Wurf 2 von 3 and the Beste Kombination/Berechneter Endwert hint text;
  #header.label placeholder unresolved — cosmetic skin follow-up; mpNZB: local SABnzbd API mock (127.0.0.1:19100, mode=version/qstatus/queue/history) executed x64+x86, window 3847 loads the queue on OnPageLoad, LEFT + DOWN x4 + ENTER on History loads the history list and screenshots show Fixture.History.One/Completed and Fixture.History.Two/Failed with the queue stats; VeraControl: local Vera Luup HTTP mock (127.0.0.1:13480, lu_sdata + lu_action) executed x64+x86, window 1972 lists Fixture Living/Fixture Bedroom, DOWN + RIGHT + DOWN + ENTER opens device dialog 1973 for Fixture Lamp, LEFT + ENTER sends lu_action SetTarget newTargetValue=0 for DeviceNum=10, screenshots show the dialog with Off/On; VolumeControl 1.0.2: volprobe fixture sets the Windows master volume endpoint to 40% unmuted, keys UP + UP + RIGHT + ENTER change it to level=62 muted=yes on x64+x86 (1.0.1 stopped at the first key because the topbar overlay grabbed focus; GetFocusControlId override fixed it); BingImage 1.0.6: live Bing HPImageArchive feed loaded by window 3356, key r (ACTION_RECORD) archives image 1/8, archive folder holds <startdate>_de-DE.jpg and <startdate>_de-DE.txt and the metadata text checks out on x64+x86; APODPlugin 1.0.7.3: new Titan skin, live NASA APOD feed fixture on x64+x86, LEFT navigates to the next entry and writes apod0.jpg/apod1.jpg in the redirected temp dir, screenshot shows the Geminids title over the image); AxisCameras 1.1.3.0: data/AxisCameras.xml fixture with one camera Fixture Cam (127.0.0.1:19548, firmware 5.0.0), window 9548 lists Cameras: 1, ENTER starts PlayLiveVideo and logs `Axis Cameras: Play live video from Fixture Cam` plus g_Player.PlayVideoStream(axrtsphttp://root:pass@127.0.0.1:19548/axis-media/media.amp?videocodec=h264&camera=1) on x64+x86 (stream playback needs a real camera; DShow error dialog closed with ESC)); FritzBox 1.0.0.0: TCP call monitor mock on 127.0.0.1:11012 sends a RING for caller 01701234567 after window init, plugin logs the connect, incoming Call action with caller, MSN filter and notification decision, and the screenshots show the call notification with 01701234567 (heading [missing label] because the 2009 package language folder does not match the path the binary reads)); VoiceMemo 1.0.1: USERPROFILE redirected into the work dir so MyMusic resolves there, fixture FixtureMemo.wav (index 0) plus FixtureKeep.wav copied to Music\Voice Memos, window 3363 defaultcontrol list, VK_DELETE opens GUIDialogYesNo, ENTER confirms deletion of FixtureMemo.wav, FixtureKeep.wav stays and the screenshot shows Deleted); MessagePlugin 1.0.5.0: WM_APP bridge fixture on x64+x86, runner posts WM_APP 32768 / WParam 24 / LParam 73 (button My Pictures -> WINDOW 2) to the main window, plugin logs MAP: using default mappings for MessagePlugin and MP switches to Pictures (Window: MediaPortal.GUI.Pictures.GUIPictures init); x64 log error 1 / x86 3 from GUIPictures loading the empty picture share plus x86 baselines); RadioTime 0.7.0.999: live OPML fixture on x64+x86, window 25650 loads the RadioTime startup URL http://opml.radiotime.com/Index.aspx?formats=...&partnerID=41&locale=en and renders the 8 top-level categories in the stock Titan skin, ENTER on By Language loads the live language list (92 Objects, 1/9 pages), log shows the page loading line and Using language en; x64 log errors 0, x86 baseline FilterChecker/SQLiteClient only); HTPCInfo 2.0.12.999: fixture sets MediaPortal.xml section HTPCInfo (sensors/TV/network/external IP/disk IO off, sectionView Overview), window 7972 logs `HTPCInfo: language de (64 strings); samples: Netzwerk / Betriebssystem`, key RIGHT cycles the section to Details and saves the settings, and data/MediaPortal.xml after clean WM_CLOSE exit has sectionView=Details; screenshots show the rendered Details view with live system data; x64 log errors 0, x86 baseline FilterChecker/SQLiteClient only); SleepControl 1.0.2: fixture sets MediaPortal.xml section SleepControl action=Shutdown, window 3360 shows the presets, key ENTER starts the 15 minute timer (log `SleepControl: timer started (15 minutes, action Shutdown)`) and key KEYR (ACTION_RECORD) cancels it (log `SleepControl: timer cancelled`), so no power action fires; screenshots show the rendered window with the Shutdown action; x64 log errors 0, x86 baseline FilterChecker/SQLiteClient only); Apollo 1.2.0.0: skin name Apollo plus a fixture tile FixtureTile.png, ApolloPlugin.Start() logs `Apollo: tile lists initialized using configured skin directory.` and rewrites PluginDefines.xml so #PluginTileList contains FixtureTile, and graceful WM_CLOSE runs Stop() which writes data/ApolloSettingsBak.xml from SkinSettings.xml (7065 bytes); x64 log errors 0, x86 baseline FilterChecker/SQLiteClient only); PowerControl 1.0.1: fixture uses the window 3361 action list (Sleep preselected), key DOWN selects Hibernate, ENTER opens GUIDialogYesNo:100 and ESC cancels so no power action executes; steps assert the window init plus the route and unroute of the confirmation dialog; screenshots show the rendered list and status line; x64 log errors 0, x86 baseline FilterChecker/SQLiteClient only),
  ShortCuter 2.1.3.1: data/ShortCuter.xml fixture defines one F12 shortcut to WindowID 2, the runner brings the MP window to the foreground and sends a real F12 (keybd_event, RawInput), the log shows ShortCut'er: Go to shortcut destination, ShortCut "Fixture Pictures" Key=<F12> -->WindowID=2 and Window: MediaPortal.GUI.Pictures.GUIPictures init on x64+x86; package 2.1.3.1 fixes the x64 RAWINPUT layout that made 2.1.3.0 ignore every key on x64; x64 errors 2 (MP HidListener NRE on WM_INPUT, GUIPictures GetShare), x86 4 (same plus FilterChecker/SQLiteClient baseline);
  Ares 1.4.0.999: skin name Ares set in MediaPortal.xml, AresPlugin.Start() enumerates skin/Ares/media/btn/unfocus, updates the #PluginTileList and #PluginTileListApollo defines in PluginDefines.xml (BreakingBad1 among the tile names) and writes data/log/AresPlugin.log ("Tile image list updated and written to xml." / "Tile image list for Apollo theme updated and written to xml."); graceful WM_CLOSE runs Stop(), which copies SkinSettings.xml to data/AresSettingsBak.xml (10517 bytes, booleansettings section); x64 errors 0, x86 baseline FilterChecker/SQLiteClient only;
  MyHexxagon 0.4.2.0: Titan and DefaultWideHD 1920x1080 skins shipped, ENTER on the focused New Game button logs `MyHexx: new game started (mode=PlayerVsComputer, level=Easy, round=1)` on x64+x86, screenshots show the rendered Titan layout and initial 3+3 stones; x64 log errors 0, x86 baseline FilterChecker/SQLiteClient only;
  MyPrograms 1.0.2.0: 1920x1080 Titan and DefaultWideHD skins shipped, fixture DB lists FixtureApp in window 3 and RIGHT+ENTER launches the configured cmd.exe marker application on x64+x86 (myprograms_marker.txt = myprograms-ok), DefaultWideHD skin run also passes P2+P3; x64 log errors 0, x86 baseline FilterChecker/SQLiteClient only;
  MyMPlayer: external-player fixture on x64+x86, MediaPortal.xml plugins MPlayer=yes plus section mplayer mplayerPath pointing at the FixtureMPlayer.exe stub, data/MPlayer_GUIPlugin.xml share Fixture Share with FixtureClip.avi; window 9533 lists the share on the shipped Titan skin, ENTER + DOWN + ENTER plays the file through MPlayer_ExtPlayer, log shows MPlayer: All Arguments: ... FixtureClip.avi and MPlayer: Player exited, mymplayer_marker.txt contains FixtureClip.avi; x64 log errors 3 (MediaInfo probe of the .mplayer pseudo file, placeholder AVI MediaInfo lookup), x86 5 (plus baseline FilterChecker/SQLiteClient);
  ScreenControl 1.0.3: window 3359 armed, OnPageLoad logs the enumerated display modes and the current mode (`ScreenControl: loaded 64 display mode(s), current 3440 x 1440 @ 100 Hz (32 bit)`), key KEYR (ACTION_RECORD) runs the Windows-default reset and logs `ScreenControl: reset to Windows default (result=True)`, screenshots show the list, current marker and reset status line on x64+x86; apply path not exercised because it changes the host display resolution; x64 log errors 0, x86 baseline FilterChecker/SQLiteClient only;
  EpgCleaner 1.0.3.999 (TV Server, x64 only): functional fixture against the cloned test TV database mptvdb_hermes_test via the runtime-tv-server harness (TvServerHost.exe raised TvServerEvent ImportEpgPrograms); EpgCleaner.log shows 1 orphan schedule, 1 orphan program and 2765 programs older than the 9 day cutoff deleted (`cleanup done: keepDays=9, removed rows=2767`), the DB afterwards holds 1438 programs with HERMES_FUTURE_EPG and HERMES_RECENT_EPG kept, HERMES_OLD_EPG/HERMES_ORPHAN_EPG removed, only HERMES_VALID_SCHEDULE in schedule and EpgCleaner_LastRun persisted; a second run removes 0 rows; x86 n/a (TV Server 1.39 is x64 only);
  ComSkipMonitored 1.0.2.999 (TV Server, x64 only): functional fixture on the cloned test TV database via the runtime-tv-server harness (TvServerHost.exe raised TvServerEvent RecordingEnded); the plugin scanned the recording table, queued HERMES_COMSKIP_REC and ran the configured comskip test double on the fixture .ts (`queued for comskip`, `scan: 1 new recording(s) queued`, `comskip finished ok`), fakeskip.out holds the .ts argument, hermes_fixture.txt was written and the queue emptied; a second run queues nothing; x86 n/a;
  TsBufferExtractor 0.6.2.999 (TV Server, x64 only): functional fixture in the runtime-tv-server harness; Start() opened the .NET Remoting HttpChannel on port 9998 and the fixture client tsbufclient.exe called ManualRecordingStarted("FixtureUser") on http://127.0.0.1:9998/TsBufferExtractorServer successfully (remoting call ok, exit 0), host Start/Stop clean (RESULT: OK), port closed after Stop(); timeshift buffer copy/merge path not exercised (needs a live TV Service timeshift session); x86 n/a;
  TvWishList 1.4.6.999 (TV Server part, x64 only): functional fixture in the runtime-tv-server harness; wish "Fixture Wish" matched the inserted EPG program HERMES_WISH_SHOW, the plugin created one schedule row (channel 2) and persisted the scheduled message (`schedule created`, `TvWishList did schedule the program`), a second pass logs `Program HERMES_WISH_SHOW already scheduled`; "No Smtp Server defined" is expected without SMTP config; x86 n/a;
  ListeningTo 0.5.0.0: process-plugin fixture on x64+x86, FixturePlay.dll starts playback of FixtureSong.mp3 through g_Player.Play(path, MediaType.Music) on the MPMain thread, log shows GetMusicInfo and the serialized PlayingInfo XML (Title Fixture Song, Artist Fixture Artist), and the mock TCP listener on 127.0.0.1:3000 captures the UTF-16 PlayingInfo XML plus the clearing message at playback end; x64 log errors 0, x86 baseline FilterChecker/SQLiteClient only;
  TVMovie++ 1.7.0.90 (TV Server, x64 only): functional fixture in the runtime-tv-server harness; the ClickFinder fixture database (audit/fixtures/TvMovieEPG/clickfinder.mdb, Sender HERMES_TV, Sendungen HERMES_FIXTURE_SHOW) was read through the packaged 32-bit Jet helper and the plugin inserted HERMES_FIXTURE_SHOW for channel 2 (Studio One HD) with the extended description, starRating 10, classification 6, parentalRating 6 and episodeName Fixture Originaltitel (`Imported 1 database entries for 1 stations`), TvMovieLastUpdate/TvMovieImportIsRunning updated; the BusinessLayer idle cleanup removes old cloned programs (epgKeepDuration 24 h); host CommonLogger hook and binding redirects were needed to surface/execute MySql.Data BeginTransaction(); x86 n/a;
  TVServerKodi 1.25.0.143 (TV Server, x64 only): official Mediaportal-Plugin-Team package, functional fixture in the runtime-tv-server harness; the plugin TCP listener on 127.0.0.1:9596 answered 51/51 assertions across Kodi PVR (PVRclientKodi:0-1 -> Protocol-Accept:0|1.25.0.143), XBMC PVR and legacy TVServerXBMC:0-3 sessions: 38 command handlers, GetChannelCount 20, ListChannels/ListTVChannels/ListRadioChannels, GetEPG returns the inserted fixture program HERMES_KODI_SHOW for channel 2 with extended fields, GetRecordingCount 72, GetScheduleCount 0, ListSchedules empty, GetChannelThumb 0|False, GetDriveSpace, GetCardSettings (2 cards), GetRecordingInfo/GetRecordingStopTime, SetUserName/GetUserName, CloseConnection and the negative protocol path; commands that call TvControl.RemoteControl against the production TV Service were not sent; x86 n/a;
  MyShares 0.1.1.0: process-plugin fixture on x64+x86; data/MyShares.xml (template) lists an existing fixture folder (Pictures, FixturePic.jpg) and a stale KnownShares entry pointing at a missing folder; both clean clients log `MyShares: Start()`, `MyShares: LoadSettings`, `adding new share: Fixture: FixturePics for ...fixture_myshares, type: Pictures`, `MyShares: start worker thread`, `worker says hello`, `MyShares: done processing servers` and after graceful WM_CLOSE `MyShares: Stop()`; SaveKnownShares rewrites the KnownShares block so data/MyShares.xml keeps the fixture share and drops the stale MissingShare entry; x64 log errors 0, x86 baseline FilterChecker/SQLiteClient only;
  DVDArt Plugin 1.0.6.0: process-plugin fixture on x64+x86; data/DVDArt_Plugin.xml enables the background scraper with delay 0, missing scan disabled and lastrun 2030-01-01, dvdart.db3 holds processed_movies tt1000001 and a minimal movingpictures.db3 movie_info row with the same IMDb id, FixtureDumpProps.dll dumps the ten published skin properties; package 1.0.6.0 ships per-architecture plugin builds (x64 against System.Data.SQLite 1.0.117.0 of the MediaPortal 1.39 x64 base, no SQLite files installed on x64; x86 against 1.0.118.0 with the wrapper and SQLite.Interop.dll), both clean clients log Initialization in progress/complete, property tags, background import 'No new movies found for import', sleep and all ten properties; x64 log errors 0, x86 log errors 2 baseline only; the earlier 1.0.5.999 x64 FileLoadException for System.Data.SQLite 1.0.118.0 is resolved;
  AudioSwitcher 1.1.3.5: process/background remote-key fixture on x64+x86; audit/fixtures/AudioSwitcher/keymap.xml adds a global keymap entry Q -> ACTION_REMOTE_RED_BUTTON (9975) and MediaPortal.xml section AudioSwitcher sets remoteKeyDialogContextMenu=1; keys KEYQ + ENTER open the context menu GUIDialogMenu 2012 and select Change playback device (log: WindowManager: route WindowPlugins.home.GUIBasicHome:35->MediaPortal.Dialogs.GUIDialogMenu:2012, DialogWindow: MediaPortal.Dialogs.GUIDialogMenu init, Audio Switcher - getting all playback devices), the screenshot shows the Select playback device list with the four host audio devices and the default device highlighted (no device is changed), and after graceful WM_CLOSE exit data/MediaPortal.xml holds the full AudioSwitcher section written by Settings.SaveSettings (remoteKeyDialogContextMenu=1, defaultPlaybackDevice empty, LAVaudioDelay=0, LAV bools); x64 log errors 0, x86 log errors 2 baseline only (FilterChecker TsReader.ax, SQLiteClient query);
   Xtreme 1.9.2: skin Xtreme, process plugin SkinTranslations enabled (pluginsdlls SkinTranslations.dll, plugins SkinTranslations.SkinTranslationsPlugin) and bundled SkinInfo window 7982 armed; steps assert Starting plugin, Using language: en-US, Translating skin..., Set property "#SkinTranslation.Translations.AllMovies.Label" to "All Movies" successful (72 entries from Translations/en-US.xml and en.xml), Window: MediaPortal.Plugins.mySkinInfo.GUISkinInfo init and Main: Exiting after graceful WM_CLOSE; 1952x1148 screenshots show the Xtreme Skin Info window; package 1.9.2 fixes the myHome/myHomePlugIns exit-button control id 200 collision with GUIHomeBaseWindow lblDate (renumbered to 210) and removes four remaining dangling includes of myHome.common.time.eXtPack.xml; x64 log errors 0, x86 log errors 2 baseline only (FilterChecker TsReader.ax, SQLiteClient query);
  IntelligentFrameCorrection 2.0.4.999: process-plugin fixture on x64+x86; data/IntelligentFrameCorrection.xml (verboselogging=yes, auto start=yes, video support=yes, isBlackBarScannerEnabled=no, scaninterval 500, stop counter 1, View Mode 4:3/16:9/21:9/Letterbox/Sidebars = Zoom, Default = Normal) and FixtureVideoSwitch.dll play FixtureVideo.wmv (320x240, 20 s) via g_Player.Play(Video); both clean clients log `I.F.C.: Config loaded!`, `I.F.C.: --> onStarted`, `I.F.C.: filename: ...FixtureVideo.wmv`, `I.F.C.: waitForPlayer -->`, `I.F.C.: screen setup starting...`, `I.F.C.: curent Aspect Ratio detected: 1,333333`, `I.F.C.: 4:3 detected`, `I.F.C.: set default view mode: Zoom`, `I.F.C.: <-- baseScreenSetup`, `I.F.C.: Screen Setup done!`, `I.F.C.: ToggleMode: Auto` and on stop `I.F.C.: --> onStopped`, `I.F.C.: reset default view mode to: Normal`; after graceful WM_CLOSE data/MediaPortal.xml holds <entry name="defaultar">Normal</entry> (cached Settings file is flushed by Settings.SaveCache on clean exit only); x64 log errors 4 (expected DirectShow filter errors without VSFilter), x86 log errors 6 (same four plus baseline FilterChecker TsReader.ax and SQLiteClient query);
   MovingPictures 1.9.0.1: SQLite fixture movingpictures.db3 (one approved movie Fixture Movie tt1000001, local_media fixture_movies/FixtureMovie.avi, import path fixture_movies, cover fixture_movies/cover.jpg, user settings row) on x64+x86; keys ENTER after 12 s open the movie view, movingpictures.log logs GUI Initialization Complete, Removed 0 movie entries., 0 file entries were marked for removal by the importer., Background artwork updater process complete., Search index built in: and SelectedMovie changed: Fixture Movie; 1952x1148 screenshots show the Titan Movies view with list entry Fixture Movie (2026), details Date of Release 15.01.2026, Genre Drama, Director Fixture Director, Actors Fixture Actor, Summary Fixture summary for the MovingPictures audit run. and counter Movies: 1; x64 log errors 18 (pre-existing Titan myHome.xml GUIControlFactory KeyNotFoundException lines), x86 log errors 2 baseline only (FilterChecker TsReader.ax, SQLiteClient query);
  mvCentral 1.0.8.999: SQLite music video fixture mvCentral.db3 (probe DB filled through the plugin's own Cornerstone data layer: import path fixture_mv, artist Fixture Artist, music video Fixture Track, local_media fixture_mv/FixtureVideo.wmv with volume serial, user settings row) plus FixtureMvProps.dll dumping the mvCentral skin properties; both clean clients log TotalArtists=1 Artists, TotalVideos=1 Videos, Hierachy=Artists, ArtistName=Fixture Artist, then after ENTER TrackView=true, Hierachy=Fixture Artist, after the second ENTER g_Player.Play(...FixtureVideo.wmv Video) and g_Player.OnStarted; 1952x1148 screenshots show Videos 1, the track list entry Fixture Track and the Now playing overlay Fixture Track 0:09 / 0:20; x64 log errors 4 (expected DirectShow noise), x86 6 (plus baseline FilterChecker/SQLiteClient);
  StreamedMP 3.2.3: skin package fixture on x64+x86; package installed into the clean client (data/skin/StreamedMP plus fonts/Default.ttf, DefaultCaps.ttf, TitleCaps.ttf), skin name StreamedMP, default Basic Home startup; both clean clients log `Main: Skin is StreamedMP using theme Skin default` and `Window: WindowPlugins.home.GUIBasicHome init`; 1952x1148 screenshots show the rendered StreamedMP Basic Home (fanart backdrop, clock widget, vertical menu MUSIC / MOVIES / WATCH YOUR SERIES / TV / TRAILERS); x64 log errors 0, x86 baseline FilterChecker/SQLiteClient only;
  TitanExtended 5.0.1.6: add-on skin fixture on x64+x86; 204 files installed into data/skin/Titan (Themes/DWHD Home, Themes/Christmas, GlobalSearch.Music.xml, IMDb+.xml), fixture SkinSettings (theme DWHD Home, #editor.mode Horizontal 2 Rows) copied to data/skin/Titan/SkinSettings.xml; both clean clients log `Main: Skin is Titan using theme DWHD Home` and `Window: WindowPlugins.home.GUIBasicHome init`; screenshots show the DWHD Home Basic Home with the theme button row (My TV, My Videos, My Music, My Pictures, Settings); without a BasicHome editor mode the button bar stays empty (upstream behaviour); x64 log errors 0, x86 baseline FilterChecker/SQLiteClient only;
  MyLyrics v2.2.2.311: lyrics-database fixture on x64+x86 (seeded LyricsDatabaseV2.db/LyricsMarkedDatabaseV2.db built by FixtureLyricsDb.exe against the packaged LyricsEngine.dll, skin DefaultWideHD because stock 1.39 DefaultWideHD ships myLyrics.xml while Titan has none; FixturePlay.dll plays FixtureSong.mp3 via g_Player.Play, MyLyrics resolves the lyric from the database and publishes #Play.Current.Lyrics=Fixture lyric line one; FixtureLyricsProp.dll logs Artist/Title/Lyrics properties; 1952x1148 screenshots show the rendered My Lyrics screen with both fixture lyric lines); P2 corrected from the earlier Titan run that only showed the "No lyric database found" dialog; x64 log errors 8, x86 10 (DefaultWideHD overlay type errors and missing music_logo.png reproduce in the stock skin baseline, x86 adds FilterChecker/SQLiteClient baseline); P4 pending.
  MPEIPlugin 1.6.0.14: MPEI store fixture on x64+x86; audit/fixtures/MPEIPlugin/InstalledExtensions.xml (template, built by MakeStore.exe from C:\OpenCode\mp-dist\MyMenu.mpe1 via MpeCore ZipProviderClass.Load + ExtensionCollection.Save) copied to data\Installer (x64)\V2 resp. data\Installer\V2 (runner now substitutes {installdir} in fixture paths and templates); both clean clients log `[MPEI] Loading settings`, `[MPEI] Repository index loaded: 312 entries` (live directory crawl) and after ENTER `[MPEI] OnClick(0) item=MyMenu` plus `Window: MPEIPlugin.GUIInfo init`; 1952x1148 screenshots show the Extension Information page for MyMenu v1.5.0.0 (Author Packstlaurent, Release Date 20.12.2013, description, action menu Uninstall/Enable/Settings/Change Log/Screenshots); x64 log errors 6, x86 log errors 8 (6 bundled DefaultWideHD videoOverlay/musicOverlay type errors plus x86 baseline FilterChecker TsReader.ax and SQLiteClient query);
  MyFilms 6.1.3.0: config/catalog fixture on x64+x86 (data/MyFilms.xml config Fixture with CatalogType 0 and AntCatalog pointing at data/MyFilmsCatalog.xml, PreCaching=yes; catalog built by MyFilmsCatalogBuilder.exe from the plugin dataset classes with one movie Fixture Movie (2026), Director Fixture Director, Category Drama, Country Germany, Length 120, Rating 8; skin DefaultWideHD because stock 1.39 DefaultWideHD ships MyFilms.xml while Titan has none and the package ships no skin files); both clean clients log Window: MyFilmsPlugin.MyFilmsGUI.MyFilms init and MyFilms.log InitConfigPreload() finished preloading Config Fixture and DB, LoadMyFilmsFromDisk(); 1952x1148 screenshots show the rendered MyFilms window (Films/Filme/Alle, 1/1 items, Fixture Movie (2026) with rating 8,0/10, Year 2026, Runtime 120 min, Category Drama, Director Fixture Director, Country Germany, Length 120, description); x64 log errors 8 (6 DefaultWideHD overlay type errors plus 2 DefaultWideHD stargood.png missing texture lines), x86 10 (plus FilterChecker/SQLiteClient baseline);
  SubtitleDownloader 3.2.0.999: library runtime fixture on x64+x86 (RuntimeTest_x64.exe/RuntimeTest_x86.exe compiled from the repo tools/RuntimeTest.cs run in the clean client root against the installed %Base%\SubtitleDownloader.dll with the save argument: assembly 3.2.0.0 loads, SubtitleDownloaderFactory lists the five providers TvSubtitles,Subdl,Podnapisi,OpenSubtitles,MovieSubtitles, the TvSubtitles episode query "Lost" S1E1 returns 2 results and SaveSubtitle downloads "Lost - 1x01 - Pilot.DVD.WAT.en.srt" (21326 bytes), summary with results=1, empty/errors=4; the other four providers fail against their public sites with 403/renamed/unreachable, unchanged upstream behaviour; output archived as audit/runs/subtitledownloader-{x64,x86}.runtimetest.txt; x64 log errors 0, x86 baseline FilterChecker/SQLiteClient only); P4 pending.
  AtmoLight 1.18.6.999 Hyperion TCP mock fixture on x64+x86 (mock_hyperion.py on 127.0.0.2/127.0.0.1:19445 records raw Hyperion frames; atmolight section: hyperionTarget yes, hyperionIP 127.0.0.2, port 19445, hyperionReconnectAttempts 0, effectMenu StaticColor, RGB 10/20/30, priorities 1 and 7; both clients log Version 1.18.6.999, HyperionHandler Initialising/Connected, Changing AtmoLight effect to: StaticColor/ LEDsDisabled, Plugin Stopped.; 11 captured protobuf frames; x64 log errors 2 from the plugin resolve of 127.0.0.2, x86 4 incl. FilterChecker/SQLiteClient), 16 blocked and 0 fail.
- P4: 82 PASS (full-install integration/skin matrix 2026-12-19: full clients audit-full-x64 and audit-full-x86 built from the clean 1.39 bases with all 82 P3-pass packages (MusicInfoHandler 2.0.0.4, WifiRemote 0.8.5.2026 and LatestMediaHandler 2.5.0.2026 included), 0 install errors; the skin matrix was re-captured on the 82-package clients (34 runs x64+x86); both clients boot to Basic Home on all 10 selectable skin roots Apollo, Ares, Avallanche, Avalon, Backdrop, DefaultWideHD, mustayaluca, StreamedMP, Titan, Xtreme (20 screenshots 1952x1148 in audit/p4/, tinted/black pixel check passed); the 7 plugin-only skin folders without references.xml/fonts.xml were also captured and are not selectable; full-install baseline log errors x64 5 / x86 6 = FilterChecker TsReader.ax (x86 only), FritzBox Manager localization folder, MPlayer missing MPlayer_ExtPlayer.xml, mpNZB/mptransmission decrypt config string, AtmoLight AtmoWinA.exe missing, FritzBox call-monitor connect failed, plus WifiRemote 4 (3 'Could not decrypt config string', Bonjour not installed) and occasional MP HidListener WM_INPUT noise; DefaultWideHD adds 6 stock videoOverlay/musicOverlay type errors that also reproduce in the clean stock skin; no skin render exceptions; earlier integration defects MovingPictures 1.9.0.1 (stock Titan overwrite, fixed 1.9.0.2) and TitanExtended 5.0.1.6 (27 stock Titan files, fixed 5.0.1.7) stay fixed), 16 blocked (P3 blocked).
- TV Server: server-only packages verified separately against
  `audit-tvserver-base` (P0/P1 PASS x64, P2 n/a); EpgCleaner, ComSkipMonitored,
  TsBufferExtractor, TvWishList, TVMovie++ and TVServerKodi additionally P3 PASS
  x64 against the runtime-tv-server harness (functional EPG cleanup,
  recording-scan/comskip, remoting-call, EPG-wish scheduling, ClickFinder EPG
  import and TVServerKodi TCP protocol fixtures on the cloned test database).

## Changes in this pass

- FileExplorer 1.7.0.999: P1+P2+P3+P4 PASS x64+x86 (no package change). P0 stays fail on the clean single-package target because File Explorer.dll references the optional plugin assemblies MP-TVSeries 4.5.1.764, MovingPictures 1.9.7.249 and Cornerstone 1.9.0.0 (all weak-named; with the dependency set present preflight is PASS and the version differences resolve by simple name: MP-TVSeries 4.5.1.999, MovingPictures 1.9.0.1/1.9.0.2, Cornerstone 1.9.0.0). P3 fixture audit/fixtures/FileExplorer (config template Trashbin=no, default folder {work}\fixture_fe; fixture folder with FixtureDoc.txt and ZZ_FixtureKeep.txt): keys DOWN DOWN select FixtureDoc.txt, LEFT focuses Menu left, ENTER opens GUIDialogMenu 2012, DOWN DOWN DOWN DOWN selects Delete, ENTER opens GUIDialogYesNo 100 and two ENTER presses confirm both prompts; FixtureDoc.txt is deleted permanently while ZZ_FixtureKeep.txt remains; final 1952x1148 screenshots show both panes listing only ZZ_FixtureKeep.txt. x64 log errors 0, x86 1 baseline (FilterChecker TsReader.ax). Full clients rebuilt from clean bases with all 77 P3-pass packages (0 install errors) and the 9-skin matrix re-captured on x64+x86 (18 screenshots, audit/p4/).

- ClickfinderProgramGuide 1.6.4.1004: P2+P3 PASS x64+x86 (no package change). Fixture audit/fixtures/ClickfinderProgramGuide/setup_db.py clones mptvdb_hermes_test via tvdb_clone.exe, clears tvmovieprogram, inserts two program/TvMovieProgram rows for today (HERMES_CPG_TIPP on channel 2 Studio One HD 20:30-22:00 TVMovieBewertung 4, HERMES_CPG_HIGHLIGHT 22:15-23:45 TVMovieBewertung 6) and sets TvMovieEnabled=true, ClickfinderDataAvailable=true, ClickfinderDatabasePath to audit/fixtures/ClickfinderProgramGuide/clickfinder.mdb, TvMovieLastUpdate yesterday 16:00, ClickfinderStartGui=Highlights and overlays off. The clean client reaches the test database through its Gentle.config; StartGuiWindow (165654465) loads the settings, passes TvServerConnected/ClickfinderDatabasePath/TvMovieEnabled/ClickfinderDataAvailable and activates HighlightsGuiWindow (1656544656) on the shipped Titan skin. Both clean clients log Window: ClickfinderProgramGuide.ClickfinderProgramGuide.StartGuiWindow init and HighlightsGuiWindow init; 1952x1148 screenshots show Movie Highlights HERMES_CPG_TIPP (Studio One HD, Spielfilm (2026), Fixture Kurzkritik ****, 20:30, 4 stars) and weitere Highlights HERMES_CPG_HIGHLIGHT (22:15), footer Letztes Update: Gestern um 16:00 and Heute 19.12.2026. The plugin writes its own log to %ProgramData%\Team MediaPortal\MediaPortal\log\ClickfinderProgramGuide.log; audit/fixtures/ClickfinderProgramGuide/check_log.py archives audit/runs/clickfinderprogramguide-{x64,x86}.pluginlog and the P3 steps assert TvServer found: Gereon-PC, ClickfinderDatabasePath, TagesTipp added to Listcontrol (HERMES_CPG_TIPP, Studio One HD, 19.12.2026 20:30:00), 1 Highlights loaded from Database, 1 Highlights added to Listcontrol and 1 Movie Highlights loaded from Database. x64 log errors 0, x86 2 baseline (FilterChecker, SQLiteClient). P4 pending. No package or repository changes in this run.
- AtmoLight 1.18.6.999: P3 PASS x64+x86 (no package change). Fixture audit/fixtures/AtmoLight: mock_hyperion.py listens on 127.0.0.2:19445 and 127.0.0.1:19445 and records the raw Hyperion protocol frames (4-byte big-endian length + protobuf HyperionRequest); hyperion_check.py decodes the frames. MediaPortal.xml section atmolight: atmoWinTarget/boblightTarget/hueTarget/ambiBoxTarget/atmoOrbTarget no, hyperionTarget yes, hyperionIP 127.0.0.2, hyperionPort 19445, hyperionReconnectAttempts 0, hyperionPriority 1, hyperionStaticColorPriority 7, OffOnStart no, RestartOnError no, remoteApiServer no, effectMenu StaticColor, StaticColorRed/Green/Blue 10/20/30; general loglevel=3. Both clean clients log "AtmoLight: Version 1.18.6.999", "AtmoLight: HyperionHandler - Initialising", "AtmoLight: HyperionHandler - Connected", "AtmoLight: Changing AtmoLight effect to: StaticColor", "AtmoLight: Changing AtmoLight effect to: LEDsDisabled" and "AtmoLight: Plugin Stopped." after graceful WM_CLOSE. The mock captured 1 connection with 11 protobuf frames (160 bytes): CLEAR priority 1, COLOR rgb 10,20,30 priority 7 duration -1 (twice), then on Stop() CLEAR priority 7, CLEAR priority 1, COLOR rgb 0,0,0 priority 7/1 duration 1000 and the same pair again. Captures archived as audit/runs/atmolight-{x64,x86}.hyperion.jsonl. x64 log errors 2 / x86 4: the two plugin lines "HyperionHandler - Error while checking IP for hostname string" / "Exception: Der angegebene Host ist unbekannt" from HyperionHostnameCheckResolve (Dns.GetHostEntry on 127.0.0.2 has no PTR record; AtmoLight keeps the configured address and connects; configured 127.0.0.1 would have been rewritten to the machine IPv6 link-local address, which TcpClient.Connect cannot use on this host) plus the x86 baseline FilterChecker TsReader.ax and SQLiteClient query lines. P4 pending. Counts: P3 75 pass / 23 blocked; P4 75 pending / 23 blocked. No package or repository changes in this run.
- SubtitleDownloader 3.2.0.999: P3 PASS x64+x86 (no package change). Library runtime fixture: audit/fixtures/SubtitleDownloader/RuntimeTest_x64.exe and RuntimeTest_x86.exe (compiled from the repo tools/RuntimeTest.cs, source stored beside them) are copied into the clean client root where the package installs %Base%\SubtitleDownloader.dll and run with the save argument; the runner step writes the harness output to audit/runs/subtitledownloader-{arch}.runtimetest.txt and asserts: assembly 3.2.0.0 loaded from the installed %Base% copy for the matching arch, providers(5)=TvSubtitles,Subdl,Podnapisi,OpenSubtitles,MovieSubtitles, TvSubtitles episode search returns results, SaveSubtitle writes a .srt with a non-zero byte count (21326 bytes) and summary with results=1. The four other providers error on the live sites (Subdl/OpenSubtitles HTTP 403, Podnapisi DNS failure, MovieSubtitles changed markup) - upstream provider behaviour, documented in the manifest. x64 log errors 0, x86 baseline FilterChecker TsReader.ax and SQLiteClient query only. audit_runner.py: assert_cmd_regex now substitutes {arch} in command and pattern and captures output with errors=replace (the harness console output is OEM-codepage, which broke the UTF-8 reader thread and produced a false P3 fail in the first trial). Counts: P3 74 pass / 24 blocked; P4 74 pending / 24 blocked. No package or repository changes in this run.
- MyLyrics v2.2.2.311: P2 corrected and P3 PASS x64+x86 (no package change). The earlier P2 screenshot on Titan showed the modal "No lyric database found" dialog, not a rendered My Lyrics window, and stock 1.39 Titan has no myLyrics.xml (stock DefaultWideHD ships it). Fixture: LyricsDatabaseV2.db and LyricsMarkedDatabaseV2.db built by audit/fixtures/MyLyrics/FixtureLyricsDb.exe against the packaged LyricsEngine.dll (one LyricsItem "Fixture Artist-Fixture Song" with two lyric lines) copied to data/database; FixturePlay.dll (ListeningTo fixture) plays FixtureSong.mp3 through g_Player.Play(path, MediaType.Music) on the MPMain thread; FixtureLyricsProp.dll logs #Play.Current.Artist/Title/Lyrics after the lyric is resolved. Both clean clients log Window: MyLyrics.GUIMyLyrics init and the property dump Fixture Artist / Fixture Song / Fixture lyric line one; 1952x1148 screenshots show the rendered My Lyrics screen with header and both fixture lyric lines. x64 log errors 8, x86 10: DefaultWideHD videoOverlay/musicOverlay type errors and missing music_logo.png scale errors (stock skin baseline) plus x86 FilterChecker/SQLiteClient baseline. P4 pending. MyLyrics writes its own MyLyrics.log only from the configuration dialog (ShowPlugin), not in normal runs.
- MyFilms 6.1.3.0: P2 and P3 PASS x64+x86 (no package change). Fixture audit/fixtures/MyFilms/MyFilmsCatalog.xml (AntMovieCatalog dataset written by MyFilmsCatalogBuilder.exe compiled from the plugin dataset classes: one movie Fixture Movie (2026), FormattedTitle/OriginalTitle/TranslatedTitle Fixture Movie, Director Fixture Director, Category Drama, Country Germany, Length 120, Rating 8, Year 2026, Description, Actors Fixture Actor) copied to data/MyFilmsCatalog.xml and audit/fixtures/MyFilms/MyFilms.xml template copied to data/MyFilms.xml (section MyFilms: NbConfig 1, ConfigName0/Default_Config/Current_Config Fixture, Menu_Config no, PreCaching yes; section Fixture: CatalogType 0 (AntMovieCatalog3), AntCatalog {work}/data/MyFilmsCatalog.xml, AntTitle1/AntSTitle FormattedTitle, AntTitle2 OriginalTitle, AntIdentItem Number, AntItem1-5 Category/Year/Director/Country/Length, StrSort FormattedTitle ASC, LayOut 0). Skin DefaultWideHD: stock 1.39 DefaultWideHD ships MyFilms.xml (window 7986), Titan has none and the package ships no skin files. Both clean clients log Window: MyFilmsPlugin.MyFilmsGUI.MyFilms init and MyFilms.log InitConfigPreload() started/finished preloading Config Fixture and DB plus LoadMyFilmsFromDisk(); 1952x1148 screenshots show the rendered MyFilms window (Films/Filme/Alle, 1/1 items, Fixture Movie (2026), rating 8,0/10, Year 2026, Runtime 120 min, Category Drama, Director Fixture Director, Country Germany, Length 120, description). x64 log errors 8 (6 DefaultWideHD videoOverlay/musicOverlay type errors plus 2 DefaultWideHD stargood.png missing texture lines; the overlay errors reproduce in the stock DefaultWideHD baseline), x86 log errors 10 (plus baseline FilterChecker/SQLiteClient). P0 stays fail (optional plugin integrations TraktPlugin, OnlineVideos, OnlineVideos.MediaPortal1, SubCentral; dependency-set preflight PASS). P4 blocked.
- Avalon 1.5.3.2 and Mustayaluca 0.6.3.1 (package fixes, P1+P2+P3 pass x64+x86, P0 fail on the editor components only): both packages shipped Interop.SHDocVw.dll as x86-only (32BITREQUIRED) in %Base%; the AnyCPU WebBrowser plugin (GUIWindow, window 16002) threw BadImageFormatException on every action in the x64 client (Mustayaluca 0.6.3.0 x64: 121 log errors, runs/mustayaluca-webbrowser-before-x64.json). Avalon 1.5.3.1 also installed WebBrowser.dll to %Plugins%\process, where MediaPortal never loads window plugins, so window 16002 could not open at all (runs/avalon-webbrowser-before-x64.json: window init absent, Home stayed visible). 1.5.3.2 installs WebBrowser.dll to %Plugins%\windows; both packages ship Interop.SHDocVw.dll rebuilt as AnyCPU (CorFlags ILONLY). Mustayaluca 0.6.3.1 installs the x86-only MustayalucaEditor.dll only on x86 (PlatformTarget_x86 condition). Clean clients x64+x86: WebBrowser window 16002 renders on the Avalon and mustayaluca skins and logs `Webbrowser: Open webbrowser with link: http://www.google.com`; x64 log errors 0, x86 baseline FilterChecker/SQLiteClient only; Avalon x64 screenshot shows the Google consent page inside the IE control. P0 stays fail: x64 preflight PASS for Mustayaluca 0.6.3.1, x86 4 errors (MustayalucaEditor.dll: SMPCheckSum 2.1.2.3366, MP-TVSeries 3.1.2.1881, OnlineVideos 1.3.0.2261, WindowPlugins 1.2.100.0); Avalon 1.5.3.2 5 errors per arch (AvalonEditor.dll: Cornerstone 1.2.3.1329, MovingPictures 1.2.3.1329, MP-TVSeries 3.1.1.1864, OnlineVideos 0.29.0.0, MyFilms 6.0.2.2788). Editors kept, not stripped. Releases v1.5.3.2 and v0.6.3.1 published (mpe1 + sha256).
- MyFilms 6.1.2.999 -> 6.1.3.0 (package fix, P1 pass x64+x86, P2 blocked): the 6.1.2.999 package did not ship GoogleTranslateAPI.dll 0.3.0.100 although Grabber.dll references it (strong-named), so the grabber translate provider could not bind; 6.1.3.0 adds GoogleTranslateAPI.dll to %Plugins%\Windows and rebuilds MyFilms.dll/Grabber.dll at 6.1.3.0 (AnyCPU, .NET 4.7.2, 0 errors), package 15 payload files, 1,046,042 B, SHA-256 a77232b10da0cf9c1f25c4cc4499a9253a2b5278166a13bf8b880b631d626e3d. Grabber.dll still references strong-named HtmlAgilityPack 1.4.9.0 while MediaPortal 1.39 ships 1.12.4.0; MediaPortal.exe.config carries bindingRedirect 0.0.0.0-1.11.999.0 -> 1.12.4.0, and preflight_mpe1.py now evaluates the target's bindingRedirects (the earlier report was a false mismatch; a package without a matching redirect, e.g. FanartHandler 4.0.5.999 CSScriptLibrary, still fails). Clean preflight x64+x86: 4 errors per arch (TraktPlugin 5.6.0.0, OnlineVideos 2.1.0.0, OnlineVideos.MediaPortal1 2.1.0.0, SubCentral 1.2.2.312 - optional plugin integrations), P0 stays fail; with the dependency set (MovingPictures 1.9.0.1 + Cornerstone, MP-TVSeries 4.5.1.999, Trakt 6.0.7.999, SubCentral 1.2.9.999, Trailers 1.3.5.126, OnlineVideos): preflight PASS. P1 pass x64+x86 on the clean clients: PluginManager loads GoogleTranslateAPI.dll 0.3.0.100, Grabber.dll 6.1.3.0 and MyFilms.dll 6.1.3.0; MyFilms.log reports 'MyFilms Version: V6.1.3.0', 'MediaPortal Version: V1.39.0.0', 'MyFilms.Init() completed'; x64 log errors 0, x86 baseline FilterChecker/SQLiteClient only. P2 blocked: the stock DefaultWideHD skin ships MyFilms.xml (window 7986) and an armed run logged 'Window: MyFilmsPlugin.MyFilmsGUI.MyFilms init' and CheckSkinInterfaceVersion V1.0, but with no MyFilms configuration/catalog the plugin immediately opens a modal GUIDialogOK (InitConfigPreload() finished without preloading Config and DB; trailer downloader NullReferenceException with conf == null) and MediaPortal never shows the main window, so no rendered frame can be captured; needs a MyFilms config + catalog fixture. P3/P4 blocked. Release v6.1.3.0 published (mpe1 + sha256).
- WatchedSynchronizer 0.5.4.4: documented dependency install path verified (no package change). The process plugin hooks MP-TVSeries (`TVSeriesPlugin.ToggleWatched`) in `Start()`, so on the clean clients `audit-base-x64/x86` PluginManager logs `Unable to start plugin: WatchedSynchronizer.WatchedSynchronizer exception: System.IO.FileNotFoundException: MP-TVSeries, Version=4.5.1.999` (runs/watchedsynchronizer-{x64,x86}.json); P0 stays fail (missing MP-TVSeries 4.5.1.999) and P1-P4 stay blocked. With the dependency set installed in the same clean client copies (MP-TVSeries-4.5.1.999-MP139.mpe1, Trailers-v1.3.5.126.mpe1, Trakt-6.0.7.999-MP139.mpe1, SubCentral-1.2.9.999-MP139.mpe1) the plugin loads (Version 0.5.4.4), logs `WatchedSynchronizer: Starting`, `WatchedSynchronizer: Started!`, `mWorkerThread started!` and stops cleanly (`Stopping`/`Stopped!`) on x64+x86 (runs/watchedsynchronizer-dep-{x64,x86}.json); x64 log errors 3 (baseline RSS window init + two MP-TVSeries empty-DB 'no such table' lines), x86 6 (same plus baseline FilterChecker/SQLiteClient). P3 stays blocked (needs populated MovingPictures and TVSeries databases plus playback events). audit_runner.py P1 fix: `Begin starting '<type>'` is logged before the plugin constructor/Start() runs, so a start that throws (`PluginManager: Unable to start plugin: ... exception: ...`) was counted as a start and the error line named the type rather than the DLL file, producing a false P1 pass; P1 now treats `Unable to start/load plugin` errors matching the DLL stem as fail. Only WatchedSynchronizer was affected (all earlier runs re-scanned: 0 other hits); manifest, status.json, AUDIT-REPORT.md and WORKQUEUE.md updated.

- SubCentral 1.2.8.999 -> 1.2.9.999 (Titan skin port, P2 corrected from fail to pass x64+x86): new 1920x1080 Titan skin files (SubCentral.xml window 84623 with hidden-menu actiongroup, SubCentral.Main.xml about textbox 912, SubCentral.Search.xml listcontrol 50/poster 911/detail labels, SubCentral.ModifySearch.xml buttons 211-217/221-226/clear 214/files textboxscrollup) plus media (hover_subcentral.png 1920x1080 from MediaPortal Base BH Subcentral.jpg, defaultSubtitles*.png, Logos); Titan already ships DialogMultiSelect.xml (window 2100, IDs 3/10/11). Package group "Titan skin files" added, version 1.2.9.0/1.2.9.999, 68 payload files, 2,776,293 B, SHA-256 cdd385d2f37301f9ae730131a2a5607427785331137554267a930c184d22f989. Static audit of the four Titan files against Titan: 0 parse errors, 0 unresolved textures, 0 unknown fonts, 0 missing imports. Clean clients audit-base-x64/x86: P2 pass, 1952x1148 screenshots show the Titan header "SubCentral - About", clock/date and about text page 1/2; x64 log errors 0, x86 baseline FilterChecker/SQLiteClient. Preflight with dependency set PASS for SubCentral and MP-TVSeries (SubCentral 1.2.2.312 -> 1.2.9.0); clean target still misses optional MyFilms/MP-TVSeries/MovingPictures/Cornerstone (P0 stays fail). P3 stays blocked (search view needs MovingPictures/MP-TVSeries as data source, manual search view needs a configured download folder). Release v1.2.9.999 published (mpe1 + sha256).
- SubCentral 1.2.7.999 -> 1.2.8.999 (package fix, P1 pass x64+x86, P2 fail): the 1.2.7.999 package shipped an ILMerge output named SubCentral_merged.dll, so the assembly identity was SubCentral_merged and MP-TVSeries could not bind its SubCentral reference (the with-dependencies preflight failed with missing assembly SubCentral 1.2.2.312); the package also installed NLog 3.1.0 over MediaPortal 1.39's NLog 1.0.0.505 in %Base% (referenced by the TitulkyCom provider). 1.2.8.999 rebuilds the plugin against External/MediaPortal 1.39 (target framework 4.7.2, CompatibleVersion 1.39.0.0 / 1.6.100.0, assembly SubCentral 1.2.8.0), merges NLog with /internalize through tools/merge.py so the output is named SubCentral.dll, drops the NLog file entry and the stale PostBuildEvent. Preflight with dependency set (MovingPictures 1.9.0.1 + Cornerstone, MP-TVSeries 4.5.1.999, MyFilms 6.1.2.999): PASS for SubCentral and PASS for MP-TVSeries (SubCentral 1.2.2.312 -> 1.2.8.0 resolved by simple name); clean 1.39 target still misses the optional MyFilms/MP-TVSeries/MovingPictures/Cornerstone assemblies (P0 stays fail). P1 pass x64+x86: PluginManager loads SubCentral.dll 1.2.8, window init SubCentral.GUI.SubCentralGUI. P2 fail: the package ships only legacy Default/DefaultWide skins; on Titan Load(SubCentral.xml) fails and the plugin opens GUIDialogOK:2002 (CannotLoadSkin), so no window renders; 1.39 skin files (Titan/DefaultWideHD) are open port work. Release v1.2.8.999 published (mpe1 + sha256).

- MPEIPlugin 1.6.0.14: P3 PASS x64+x86 and P2 corrected to a real render on skin DefaultWideHD. Fixture audit/fixtures/MPEIPlugin/InstalledExtensions.xml (template with {work}/{installdir}, built by MakeStore.cs/MakeStore.exe from C:\OpenCode\mp-dist\MyMenu.mpe1 through MpeCore ZipProviderClass.Load + ExtensionCollection.Save) copied to data\Installer (x64)\V2\InstalledExtensions.xml (x64) resp. data\Installer\V2\InstalledExtensions.xml (x86); audit_runner.py now substitutes {installdir} in fixture paths and templates. Manifest sets skin DefaultWideHD, keys ENTER after 6 s, graceful_exit; steps assert `[MPEI] Loading settings`, `[MPEI] OnClick(0) item=MyMenu` and `Window: MPEIPlugin.GUIInfo init`. Both clean clients log the MPEI repository index crawl (312 entries) and open the Extension Information page for MyMenu v1.5.0.0; screenshots show the DefaultWideHD info page with author, release date, description and the action menu. x64 log errors 6, x86 log errors 8: the 6 bundled DefaultWideHD videoOverlay/musicOverlay type errors (reproduce in a stock DefaultWideHD baseline) plus x86 FilterChecker TsReader.ax and SQLiteClient query. Correction: the earlier P2 pass was recorded on skin Titan, where the package has no myextensions2.xml (Titan ships none) and OnPageLoad threw NullReferenceException at btnSortBy; the old x86 run log already carried that exception. Open follow-up: skin fallback in MPEIPlugin (e.g. 1.6.0.15) so the window also loads on Titan. P4 pending. Resolved in 1.6.0.15: package ships 1920x1080 Titan skin files (group TitanSkin, %Skin%\Titan), OnPageLoad guards a missing facade/sort button, Force to uninstall on update = no; P0-P3 re-verified on skin Titan x64+x86 (x64 log errors 0, x86 baseline only), release v1.6.0.15 published (mpe1 + sha256).

- StreamedMP 3.2.3: P3 PASS x64+x86 (skin package, no plugin DLL). Manifest package path updated to C:\OpenCode\StreamedMP\dist\StreamedMP-3.2.3-MP139.mpe1 (stale fixed_releases path). Package installed into the clean client (5121 files: data/skin/StreamedMP + fonts/Default.ttf, DefaultCaps.ttf, TitleCaps.ttf), MediaPortal.xml skin name StreamedMP, default Basic Home startup. Both clean clients log `Main: Skin is StreamedMP using theme Skin default`, load the StreamedMP references.xml/fonts.xml, build the packedgfx texture cache and log `Window: WindowPlugins.home.GUIBasicHome init`; graceful WM_CLOSE logs `Main: Exiting`. Steps assert the skin line, the BasicHome init line, fonts/Default.ttf and Main: Exiting; 1952x1148 screenshots show the rendered StreamedMP Basic Home. x64 log errors 0; x86 log errors 2 baseline only (FilterChecker TsReader.ax, SQLiteClient query). P4 pending. No package changes.

- TitanExtended 5.0.1.6: P3 PASS x64+x86 (add-on skin package, no plugin DLL). Manifest package path updated to C:\OpenCode\TitanExtended\dist\TitanExtended-5.0.1.6-MP139.mpe1. Package installed into the clean client (204 files into data/skin/Titan incl. Themes/DWHD Home, Themes/Christmas, GlobalSearch.Music.xml, IMDb+.xml); fixture audit/fixtures/TitanExtended/SkinSettings.xml (baseline Titan SkinSettings with theme name DWHD Home and stringsetting #editor.mode Horizontal 2 Rows, the layout choice of the theme BasicHome editor) copied to data/skin/Titan/SkinSettings.xml. Both clean clients log `Main: Skin is Titan using theme DWHD Home` and `Window: WindowPlugins.home.GUIBasicHome init`; steps assert the theme line, the BasicHome init line, Themes/DWHD Home/theme.xml, GlobalSearch.Music.xml and Main: Exiting; 1952x1148 screenshots show the DWHD Home Basic Home with the theme button row. Observation: without a #editor.mode stringsetting the DWHD Home button bar is empty (the theme includes match only Carousel / Horizontal 2 Rows / Text Only and the theme BasicHome editor writes #editor.mode via skin.setstring); the upstream 5.0.1.5 theme files are byte-identical to the port apart from the font fixes, so this is upstream behaviour, not a port defect. x64 log errors 0; x86 log errors 2 baseline only. audit_runner.py fix: packages that install no managed plugin DLL now get P1 n/a and P2 n/a instead of P1 fail / P2 pending (both skin packages were re-run after the fix). P4 pending. No package changes.

- mvCentral 1.0.8.999: P3 PASS x64+x86. Fixture audit/fixtures/mvCentral/mvCentral.db3 (built by MvFixtureBuilder.exe + build_fixture.py from a probe-created DB; one import path fixture_mv, artist Fixture Artist, music video Fixture Track, local_media FixtureVideo.wmv with the C: volume serial, user settings row) copied to data/database/mvCentral.db3; FixtureMvProps.dll (test process plugin, IPluginReceiver) dumps the mvCentral skin properties; MediaPortal general loglevel=3 (debug). Initial dump logs TotalArtists=1 Artists, TotalVideos=1 Videos, Hierachy=Artists, ArtistName=Fixture Artist; first ENTER opens the artist track view (TrackView=true, Hierachy=Fixture Artist), second ENTER plays the fixture video (g_Player.Play(...FixtureVideo.wmv Video), g_Player.OnStarted() ... media:Video). 1952x1148 screenshots show mvCentral | Artists, Videos 1, the track list entry Fixture Track and the Now playing overlay Fixture Track 0:09 / 0:20. x64 log errors 4 (expected DirectShow filter errors without VSFilter), x86 log errors 6 (same four plus baseline FilterChecker TsReader.ax and SQLiteClient query). The first trial failed on the second ENTER because the local media row lacked the volume serial (MediaNotAvailable dialog + plugin custom dialog InvalidCastException); fixed in the fixture builder. P4 pending. No package changes.

- MovingPictures 1.9.0.1: P3 PASS x64+x86. Fixture audit/fixtures/MovingPictures/movingpictures.db3 (built by build_fixture.py from a probe-created schema; one approved movie Fixture Movie tt1000001, local_media fixture_movies/FixtureMovie.avi, import path fixture_movies, cover fixture_movies/cover.jpg, user settings row) copied to data/database/movingpictures.db3; MediaPortal general loglevel=3 (debug) so MediaPortal.log carries the window init token and movingpictures.log carries info/debug lines; keys ENTER after 12 s open the movie view. Both clean clients log Window: MediaPortal.Plugins.MovingPictures.MainUI.MovingPicturesGUI init, movingpictures.log: Successfully Opened Database, GUI Initialization Complete, Removed 0 movie entries., 0 file entries were marked for removal by the importer., Background artwork updater process complete., Search index built in:, SelectedMovie changed: Fixture Movie and #MovingPictures.SelectedMovie.title = "Fixture Movie". 1952x1148 screenshots show the Titan Movies view with the list entry Fixture Movie (2026), details Date of Release 15.01.2026, Genre Drama, Director Fixture Director, Actors Fixture Actor, Summary Fixture summary for the MovingPictures audit run., the fixture cover and the counter Movies: 1. x64 log errors 18 (pre-existing Titan myHome.xml GUIControlFactory KeyNotFoundException lines, unchanged from the P2 baseline); x86 log errors 2 baseline only (FilterChecker TsReader.ax, SQLiteClient query). audit_runner.py gained the binary_template fixture option (UTF-8 and UTF-16LE {work} substitution) and the MovingPictures fixture media folder audit/fixtures/MovingPictures/fixture_movies. P4 pending. No package changes.

- Xtreme 1.9.2: P2+P3 PASS x64+x86 (skin package with bundled SkinInfo window and SkinTranslations process plugin) and package fixes. Fixture: skin Xtreme, SkinTranslations enabled (pluginsdlls SkinTranslations.dll, plugins SkinTranslations.SkinTranslationsPlugin), window 7982 armed with class MediaPortal.Plugins.mySkinInfo.GUISkinInfo; steps assert the SkinTranslations start/language/translate lines, the #SkinTranslation.Translations.AllMovies.Label property line, the GUISkinInfo window init and Main: Exiting after graceful WM_CLOSE; the 1952x1148 screenshots show the Xtreme Skin Info window (header Skin Info, XTREME logo, author/version/supported plugins list). Package 1.9.2 fixes two 1.39 skin issues found in the run: the exit button control id 200 in myHome.xml/myHomePlugIns.xml (root skin and Hero Day/Horus themes) collided with GUIHomeBaseWindow lblDate and is renumbered to 210; four remaining dangling includes of myHome.common.time.eXtPack.xml (a file only the separate eXtension pack provides) are removed. Preflight PASS x64+x86 (XtremeMenuEditor.dll x86-only via PlatformTarget_x86 condition, 4724/4725 package files); x64 log errors 0, x86 log errors 2 baseline only. Release v1.9.2 published (mpe1 + sha256). P4 pending.

- AudioSwitcher 1.1.3.5: P3 fixture (x64+x86) and P2 correction. The plugin is not a skin window plugin: GUIWindow.GetID is 16200 but Init() never loads a skin; it subscribes GUIWindowManager.OnNewAction and opens the standard GUIDialogMenu 2012 when the configured remote-key action fires (ACTION_REMOTE_RED_BUTTON 9975, settings section AudioSwitcher remoteKeyDialogContextMenu=1). Fixture audit/fixtures/AudioSwitcher/keymap.xml adds Q -> 9975 to the global keymap; runner keys KEYQ + ENTER select "Change playback device" and open the Select playback device dialog (log: route GUIDialogMenu:2012, DialogWindow init, "Audio Switcher - getting all playback devices"; screenshot shows the four host devices with the default highlighted, no device changed). After graceful WM_CLOSE data/MediaPortal.xml holds the full AudioSwitcher section written by Settings.SaveSettings. P2 n/a (no own window), P3 PASS x64+x86, P4 pending. x64 log errors 0, x86 baseline FilterChecker/SQLiteClient only. audit_runner.py gained KEYQ (0x100|0x51). No package changes.

- TVServerKodi 1.25.0.143 (TV Server): added to the audit inventory as the 98th package (official Mediaportal-Plugin-Team release TVServerKodi-v1.25.0.143.mpe1, sha256 8e46ed2fa900ebe4...). P0 preflight PASS against audit-tvserver-base (tvserver_x64, 1 package file, 7 weak-named reference version differences resolved by simple name); P1 PASS in the runtime-tv-server harness (plugin started, Start listening on port 9596, clean stop, RESULT: OK); P2 n/a; P3 fixture: fixture EPG program HERMES_KODI_SHOW inserted for channel 2, a TCP client drives the plugin protocol on 127.0.0.1:9596 in Kodi PVR (PVRclientKodi:0-1), XBMC PVR (PVRclientXBMC:0-1) and legacy TVServerXBMC:0-3 sessions - 38 handlers listed by "?", GetVersion 1.39.0.0, GetChannelCount 20, ListChannels 36 entries (16 in All Channels with HERMES_KODI_SHOW), ListTVChannels 16, ListRadioChannels 4, GetEPG returns HERMES_KODI_SHOW with extended fields, GetRecordingCount 72, GetScheduleCount 0, ListSchedules empty, GetChannelThumb 0|False, GetDriveSpace, GetCardSettings 2 cards, GetRecordingStopTime/GetRecordingInfo, SetUserName/GetUserName, IsRecording/IsTimeshifting, CloseConnection and the rejected BogusProtocol path; 51/51 assertions. Commands that reach the production TV Service via TvControl.RemoteControl (ListRecordings, ListRecordedTV, GetSignalQuality, AddSchedule, UpdateSchedule) were deliberately not sent. Harness: TvServerHost FakeControllerProxy returns 1.39.0.0 for IController.GetAssemblyVersion. x86 n/a (TV Server 1.39 x64 only), P4 pending. No package changes.

- MyShares 0.1.1.0: P3 fixture. audit/fixtures/MyShares/MyShares.xml (template with {work}) copied to data/MyShares.xml; Settings sets SampleInterval 60, FolderRecursionDepth 2, MaxNumFailures 2, IgnoreHiddenFiles/IgnoreSystemFiles False and zero size limits; KnownShares holds Share_1 (mediatype Pictures, path {work}\fixture_myshares with FixturePic.jpg, sharename Fixture: FixturePics) and Share_2 (Movies, non-existent folder, Fixture: MissingShare). MediaPortal.xml enables pluginsdlls MyShares.dll and plugins MyShares. Both clean clients log "PluginManager: Begin starting 'MyShares.Plugin'", "MyShares: Start()", "MyShares: LoadSettings", "adding new share: Fixture: FixturePics for <work>\fixture_myshares, type: Pictures", "MyShares: start worker thread", "worker says hello" (MySharesThread), "MyShares: done processing servers" and after graceful WM_CLOSE "MyShares: Stop()". Stop() calls SaveKnownShares, which rewrites the KnownShares block from the in-memory list: data/MyShares.xml afterwards still contains Share_1 with the fixture path and no longer contains MissingShare (findstr check). x64 log errors 0; x86 log errors 2 baseline only (FilterChecker TsReader.ax, SQLiteClient query). P4 pending. No package changes.

- TVMovie++ 1.7.0.90 (TV Movie EPG import++, TV Server): P3 fixture. audit/fixtures/TvMovieEPG/make_clickfinder.vbs builds a Jet 4.0 ClickFinder database (Sender HERMES_TV, Sendungen HERMES_FIXTURE_SHOW now-30m..now+90m, SendungenDetails) with 32-bit cscript/ADOX; setup_db.py clones mptvdb_hermes_test, inserts the TvMovieMapping row (channel 2 -> HERMES_TV) and the TvMovie* settings. TvServerHost runs the plugin for 265 s (import timer fires at 180 s, BusinessLayer insert thread exits 60 s after the insert): TvMovie++.log shows "Mapped 1 stations for EPG import", "Importing 1 time frame(s) for MP channel [1/1] - Studio One HD", "Inserted 1 programs" and "Imported 1 database entries for 1 stations", and the program table holds HERMES_FIXTURE_SHOW on channel 2 with the extended description (Folge/Aus/Wertung/Regie/Mit/FSK), starRating 10, classification 6, parentalRating 6 and episodeName Fixture Originaltitel. Harness: TvServerHost.cs now hooks CommonLogger.Instance so TvLibrary.Log lines land in tvshost.log, and TvServerHost.exe.config carries the TvService.exe.config binding redirects (System.Threading.Tasks.Extensions 4.2.4.0, System.Runtime.CompilerServices.Unsafe 6.0.3.0); without the redirect MySql.Data BeginTransaction() fails and TvBusinessLayer.InsertProgramsMySql silently inserts nothing. The plugin hardcodes mptvdb.<table> in Helper.CreateOrClearTvMovieProgramTables() and touches the empty plugin-only TVMovieProgram/TvMovieSeriesMapping/TVMovieEpisodeMapping tables in MpTvDb. x86 n/a (TV Server x64 only), P4 pending. No package changes.

- ListeningTo 0.5.0.0: P3 fixture. FixturePlay.dll (test process plugin, IPluginReceiver) is enabled via MediaPortal.xml and starts playback of FixtureSong.mp3 (8 s MPEG1 Layer III with ID3v2 tag Fixture Song / Fixture Artist / Fixture Album) through MediaPortal's own g_Player.Play(path, MediaType.Music) on the MPMain thread after a WM_APP 32768 / WParam 24 message from the runner. data/ListeningTo.xml enables SendMusic and SendToOtherPC (ServerHost 127.0.0.1, port 3000 hardcoded) and disables the messenger transports. The log shows Settings.Load(), GetMusicInfo for the fixture mp3 and the serialized PlayingInfo XML; the mock TCP listener mock_listeningto.py on 127.0.0.1:3000 received the UTF-16 PlayingInfo XML (<Playing>true</Playing>, Title/Artist/Album from the mp3 tags, Length 80790000) and the clearing message at playback end (captures in audit/runs/listeningto-x64.received.txt and -x86.received.txt). Preflight PASS x64+x86, P0/P1/P3 PASS, P2 n/a (process plugin), P4 pending. x64 log errors 0; x86 2 baseline only (FilterChecker TsReader, SQLiteClient MusicDatabase query). No package changes.

- Ares 1.4.0.999: P3 fixture for the bundled AresPlugin process plugin. MediaPortal.xml skin name set to Ares; Start() rewrites the #PluginTileList / #PluginTileListApollo defines from the package tile images in skin/Ares/media/btn/unfocus (PluginDefines.xml), logs the update lines to data/log/AresPlugin.log, compares the remote and local version files (8 vs 9 -> No updates available, the dead Movieweb RSS feed logs its error line) and Stop() backs up SkinSettings.xml to data/AresSettingsBak.xml on graceful WM_CLOSE. Steps assert the skin log line, both AresPlugin.log update lines, the tile define with BreakingBad1, the backup with its booleansettings section, Main: Exiting and the Stop() log line. Preflight PASS x64+x86 (2182 package files), P0/P1/P3 PASS, P2 n/a (process plugin), P4 pending. x64 log errors 0; x86 2 baseline only (FilterChecker TsReader, SQLiteClient MusicDatabase query). No package changes.
- ShortCuter 2.1.3.1: P3 fixture and package fix. The 2.1.3.0 package parsed the RawInput keyboard event at a fixed offset 16, which is only correct in the 32-bit header layout; on the x64 client every key was read as key-up and no shortcut fired. `RAWINPUT` now uses `LayoutKind.Sequential` (header 16/24 bytes x86/x64), assembly version 2.1.3.1. Fixture `data/ShortCuter.xml` defines one shortcut (Fixture Pictures, F12, WindowID 2); the runner (`input_mode` sendinput, foreground activation) sends a real F12 so the plugin raw-input filter sees it, logs `Go to shortcut destination, ShortCut "Fixture Pictures" Key=<F12> -->WindowID=2` and MP opens GUIPictures. Preflight PASS x64+x86, P0/P1/P3 PASS, P2 n/a (hidden shortcut helper), P4 pending. x64 log errors 2 (MP 1.39 HidListener NullReferenceException on WM_INPUT from the synthetic key, GUIPictures GetShare on the empty clean picture share), x86 4 (same plus FilterChecker/SQLiteClient baseline). New release v2.1.3.1.
- PowerControl 1.0.1: P3 fixture. Window 3361 defaultcontrol 3 (listcontrol) preselects Sleep in the six-entry action list (Sleep, Hibernate, Shutdown, Restart, Log off, Lock). Keys DOWN (Hibernate), ENTER (PowerControlWindow.Confirm opens GUIDialogYesNo:100) and ESC (cancel) exercise the confirmation path without executing a power action; steps assert the window init line, `WindowManager: route PowerControl.PowerControlWindow:3361->MediaPortal.Dialogs.GUIDialogYesNo:100` and the matching unroute line. Screenshots show the rendered list, header and status line. Preflight PASS x64+x86, P0/P1/P2/P3 PASS, P4 pending. x64 log errors 0; x86 2 baseline only (FilterChecker TsReader, SQLiteClient MusicDatabase query). No package changes. Cosmetic follow-up: after the dialog closes the focus highlight sits on the topbar Back overlay while the list rows render dim.
- Apollo 1.2.0.0: P3 fixture for the bundled ApolloPlugin process plugin. MediaPortal.xml skin name set to Apollo and a fixture tile `data/skin/Apollo/Media/Tiles/FixtureTile.png` (64x64 PNG) added before launch. ApolloPlugin.Start() logs `Apollo: tile lists initialized using configured skin directory.` and UpdateTileLists() rewrites `data/skin/Apollo/PluginDefines.xml` so the `#PluginTileList` define contains FixtureTile; graceful WM_CLOSE runs Stop(), which copies SkinSettings.xml to `data/ApolloSettingsBak.xml` (7065 bytes, section booleansettings). Steps assert the init line, FixtureTile inside the define, the backup file with its booleansettings section and Main: Exiting. Preflight PASS x64+x86, P0/P1/P3 PASS, P2 n/a (process plugin), P4 pending. x64 log errors 0; x86 2 baseline only (FilterChecker TsReader, SQLiteClient MusicDatabase query). No package changes.
- SleepControl 1.0.2: P3 fixture and package update. Adds Log.Info lines for timer start and cancel, bumps the assembly/package version to 1.0.2.0 and sets Force to uninstall on update = no (1.0.1 shipped yes). MediaPortal.xml section SleepControl action=Shutdown; window 3360 default selection 15 minutes; ENTER logs `SleepControl: timer started (15 minutes, action Shutdown)`, KEYR (keymap r -> ACTION_RECORD) logs `SleepControl: timer cancelled`; the timer is cancelled inside the run so no power action fires. Steps assert the window init line, both timer lines and Main: Exiting. Preflight PASS x64+x86, P0/P1/P2/P3 PASS, P4 pending. x64 log errors 0; x86 2 baseline only (FilterChecker TsReader, SQLiteClient MusicDatabase query). New release v1.0.2.
- HTPCInfo 2.0.12.999: P3 fixture and manifest updated from 2.0.10 to the current release. MediaPortal.xml section HTPCInfo sets refreshSeconds 2, showSensors/showTvService/showNetwork/showExternalIp/showDiskIo no and sectionView Overview. Window 7972 loads the language files from data/language/HTPCInfo and logs `HTPCInfo: language de (64 strings); samples: Netzwerk / Betriebssystem`; key RIGHT (ACTION_MOVE_RIGHT) runs CycleSection(1) Overview -> Details and HTPCInfoSettings.Save(), and after graceful WM_CLOSE exit data/MediaPortal.xml contains <entry name="sectionView">Details</entry>. Steps assert the window init line, the language loader line, Main: Exiting and the saved value. Screenshots show the rendered Details view with live machine/OS/CPU/memory/drive data. Preflight PASS x64+x86, P0/P1/P2/P3 PASS, P4 pending. x64 log errors 0; x86 2 baseline only (FilterChecker TsReader, SQLiteClient MusicDatabase query).
- RadioTime 0.7.0.999: P3 fixture. Window 25650 loads the RadioTime OPML index live from OnPageLoad (http://opml.radiotime.com/Index.aspx?formats=...&partnerID=41&locale=en) and the stock Titan skin renders the 8 top-level categories (By Language, By Location, Live TV, Local Radio, Music, Podcasts, Sports, Talk). The manifest presses ENTER on the preselected By Language entry after a 5 s delay; DoListSelection fetches the live category page and the second screenshots show the language list (92 Objects, 1/9 pages, parent .. entry). Steps assert the window init line and "RadioTime page loading :http://opml.radiotime.com/Index.aspx". x64 log errors 0, x86 baseline FilterChecker/SQLiteClient only. P4 remains pending.
- MessagePlugin 1.0.5.0: P3 fixture. The package already ships its default mapping (`defaults\InputDeviceMappings\MessagePlugin.xml`); the runner gained a manifest directive `messages` that posts raw window messages to the MediaPortal main window. The fixture posts `WM_APP` (32768) with WParam 24 and LParam 73 (mapped button "My Pictures" -> WINDOW 2); the plugin receives it in its `IPluginReceiver.WndProc`, passes the code to `InputHandler.MapAction` and MP switches to the Pictures window (`Window: MediaPortal.GUI.Pictures.GUIPictures init`). Both clean clients log `MAP: using default mappings for MessagePlugin` at load. x64 log errors 1 and x86 3: the single extra line is `VirtualDirectory:GetShare` from GUIPictures loading the empty picture share of the clean config, x86 adds the baseline FilterChecker/SQLiteClient messages. P4 remains pending.
- VoiceMemo 1.0.1: P3 fixture (`audit/fixtures/VoiceMemo/make_wavs.py`). Two WAV fixtures are copied into `{work}\profile\Music\Voice Memos` and USERPROFILE points at `{work}\profile`, so `Environment.SpecialFolder.MyMusic` resolves inside the work dir. Window 3363 (defaultcontrol 3 listcontrol) selects the newer FixtureMemo.wav; VK_DELETE (keymap `delete` -> ACTION_DELETE_ITEM 80) opens GUIDialogYesNo:100 and ENTER confirms; the plugin deletes FixtureMemo.wav, keeps FixtureKeep.wav and the screenshot shows the remaining entry plus the status line `Deleted.`. x64 log errors 0, x86 baseline FilterChecker/SQLiteClient only. P4 remains pending.
- FritzBox 1.0.0.0: P3 fixture (`audit/fixtures/FritzBox/mock_callmonitor.py`). The mock listens on 127.0.0.1:11012 and sends one FRITZ!Box call monitor RING for caller 01701234567 once the FritzBox window init appears in the run log; MediaPortal.xml section FRITZ!Box Manager points the plugin at 127.0.0.1:11012. Both clean clients log "Call monitor is connected with 127.0.0.1:11012", the incoming Call action with "Caller: 01701234567", "Phone book is disabled. Notification will be shown" and "New call", and the screenshots show the incoming-call notification with the number. Plugin baseline: the 2009 package installs languages to `%Language%\FritzBox` while the binary reads `%Language%\FritzBox Manager` (LocalizeStrings error, `[missing label]` heading) and the HTTP phone book login fails against the TCP-only mock. P4 remains pending.
- AxisCameras 1.1.3.0: P3 fixture (`audit/fixtures/AxisCameras/AxisCameras.xml` plus `snapshot.jpg`). `data/AxisCameras.xml` (section camera entry cameras, XmlSerializer ArrayOfCamera XML) configures one camera Fixture Cam at 127.0.0.1:19548; window 9548 lists the camera (Cameras: 1) instead of the empty-state dialog, and ENTER on the facade logs `Axis Cameras: Play live video from Fixture Cam` and `g_Player.PlayVideoStream(axrtsphttp://root:pass@127.0.0.1:19548/axis-media/media.amp?videocodec=h264&camera=1)`. Playback needs a real Axis camera, so MP logs two DShow graph errors and shows Unable to play; ESC closes it before the screenshot. P4 remains pending.
- MPCleaner 1.1.2.0 (release asset on `gheitmann/MPCleaner`): removed the MyFilms
  assembly reference, aligned the System.Data.SQLite reference per architecture
  (1.0.117 x64, 1.0.118 x86), set CompatibleVersion 1.39.0.0. Clean 1.39 x64+x86
  preflight PASS; P1 PASS in both isolated clients; P2 n/a (process plugin).
  P3 PASS x64+x86 with a functional Pictures-cleanup fixture (MPCleaner.xml,
  PictureDatabase.db3, orphan thumb deleted, log counter 41); P4 pending.
- MultiShortcut 2.7.0.0: P3 fixture extends `audit/fixtures/MultiShortcut.xml`
  with directory/exefile/arguments (`cmd.exe /C echo multishortcut-ok>marker`);
  clean x64+x86 P0/P1/P2/P3 PASS in the isolated clients, marker assertion hit in
  both runs. P4 remains pending.
- MyAlarm 3.0.0.0: P3 fixture (`audit/fixtures/MyAlarm/make_alarms.py`) writes
  `data/Alarms.xml` with one enabled non-recurring alarm due about one minute
  after launch. Opening window 50900 loads MyAlarm; both clean 1.39 clients log
  `MyAlarm: FixtureAlarm fired at <timestamp>` and route to `GUIDialogMenu:2012`.
  P4 remains pending. MyAlarm logs one wrong-thread LoadSkin error from its own
  background dialog worker when the alarm fires.
- audit-base-x86: added the missing native `x86\SQLite.Interop.dll` companion for
  its System.Data.SQLite 1.0.118 wrapper so SQLite-based x86 fixtures can run.
- MediaTip 2.1.0: P3 fixture (`audit/fixtures/MediaTip/media`: 1 mp3, 1 mkv,
  2 pictures, 4110 bytes) copied to the work dir; `MediaPortal.xml` section
  MediaTip sets roots/readTags/refreshSeconds via the runner's new `mp_entries`
  manifest hook. Opening window 7980 runs the library scan and both clean 1.39
  clients log the exact per-type counts and byte total. P4 remains pending.
- NetworkDriveReconnector 0.5.999: P3 fixture
  (`audit/fixtures/NetworkDriveReconnector/NetworkDriveReconnector.xml`)
  copied to `data/` and configures one mapping Y: ->
  `\\127.0.0.1\audit_missing_share`. At client start the process plugin reads
  the config and calls `WNetAddConnection2`; both clean 1.39 clients log
  `reconnect Y: -> \\127.0.0.1\audit_missing_share failed (error 67)`. This is
  a negative-path check of the reconnect logic; no SMB share was available on
  the host. P4 remains pending.
- OneButtonMusic 2.0.2.0: P3 fixture (`audit/fixtures/OneButtonMusic/music`:
  two small silent WAVs plus an ignored readme.txt) copied to the work dir;
  `MediaPortal.xml` section `onebuttonmusic` sets `autoplayonstart=yes`,
  `autoplayonstartparm=load folder` and the fixture path through `mp_entries`.
  Both clean 1.39 clients log `OneButtonMusic: AutoPlay on startup.` and
  `OneButtonMusic: Added 2 songs from folder <path>.` in the process plugin's
  `Start()` call. P4 remains pending.
- MyVideoImporter 1.2.0.0: P3 fixture (`audit/fixtures/MyVideoImporter/videos`:
  FixtureMovie.mkv, 2222 bytes) copied to the work dir and configured as the
  movie share through `MediaPortal.xml` section `movies` (`sharepath0`,
  `sharescan0=yes`). Activating window 99555 starts `VideoImporter`; both clean
  1.39 clients write to the plugin's own NLog file `data/log/MyVideoImporter.log`:
  `MyVideo Importer is started.`, `Scan of MyVideo folders.`, `Started watching
  '<work>\fixture_videos' - Path is now being monitored for changes.` and
  `Add new file <work>\fixture_videos\FixtureMovie.mkv to IMDB fetch queue.`
  Plugin-side errors in the MediaPortal log: x64 2, x86 4 (x86 additionally the
  baseline FilterChecker/SQLiteClient lines) — `IMDBFetcher ... grabber script
  not found: data\scripts\MovieInfo\TI_IMDB.csscript` (clean 1.39 baseline has no
  MovieInfo grabber scripts) and `No translation found for id 199555` from the
  plugin's skin. The local scan/queue path is verified; IMDB lookup did not
  complete because the grabber script is absent. P4 remains pending.
- MyEmulators: P3 fixture (`audit/fixtures/MyEmulators/myEmulators.db3`, built by
  `make_db.py` to match DB.cs; FixtureRom.bin in `roms/`) copied to
  `data/database/myEmulators.db3` with one emulator (noarguments=False) pointing
  at the fixture ROM directory and `cmd.exe /C echo emulator-ok>emulator_marker`.
  `audit_runner.py` now supports manifest `keys` sequences (PostMessage
  WM_KEYDOWN/UP after the window reaches >=800x600). Window 50910: ENTER opens
  the ROM list, DOWN selects FixtureRom.bin, ENTER executes the emulator with
  `%ROM%` replaced; both clean 1.39 clients log `Loading emulator: FixtureEmu`,
  `Listing files in dir: ...`, `Executing: C:\Windows\System32\cmd.exe ...` and
  write the marker containing `emulator-ok`. Re-run also replaced the previous
  160x28 title-stub screenshots with 1952x1148 ones. P4 remains pending.
- MPSync 1.0.5.999: P3 fixture (`audit/fixtures/MPSync`: MPSync.xml template,
  `client/nested/poster.jpg`, `client/sub/cover.jpg`) copied to `data/MPSync.xml`
  and the work dir; folders-only config (databases=no, thumbs=yes, direction 1
  client-to-server, method 0) with an empty server target created by the
  runner's new `mkdir` fixture option and `{work}` substitution in template
  fixtures. Both clean 1.39 clients log the init/config lines and folder-sync
  start/complete in MediaPortal.log, and the `[Process] THUMBS` cycle plus
  `[copy_Objects]` entries in `data/log/mpsync.log`; both nested files arrive in
  `fixture_sync_server` with matching content. Note: the plugin's original
  `getobjectsDetails` derives the relative folder from the first path separator
  after the root, so root-level files are skipped; the fixture uses nested files.
  P4 remains pending.
- Backdrop 1.39.0.48: P3 fixture (`audit/fixtures/Backdrop/DayNight.xml` copied
  to `data/DayNight.xml`, mode Day with four phase start times) executed
  x64+x86. Both clean clients load DayNight.Backgrounds.dll 0.2.0.0, start
  Backdrop.DayNight.DayNightPlugin and log
  `DayNight: Titan:False:day:night`: settings valid (mode day), Titan has no
  Media/DayNight/skin-support.xml so supported=False and the original
  backgrounds remain. Negative/unsupported-skin path only; x64 log errors 0,
  x86 only baseline FilterChecker/SQLiteClient messages. P4 pending.
- MySleepTimer 2.0.3.0: P3 fixture sets section MySleepTimer in
  MediaPortal.xml (AutoActivate=yes, AutoActivateTime next minute via the
  runner placeholder `{future:75:%H:%M:00}`, Step=1, SleepBehavior=`Exit
  MediaPortal`, NotifyBeforeSleep=0, NotifyTimeOut=1,
  UsePowerSchedulerSettings=no). Both clean clients x64+x86 log
  `MySleepTimer: Settings.Load()`, `AutoActivate enabled, trigger at HH:MM:00`
  and `AutoActivateShutdownTimer: Shutdown Timer set to 1 minutes!`; one
  minute later the timer fires, the plugin's timer worker logs one
  wrong-thread LoadSkin error for its notify dialog, then `Main: Exiting` and
  the clean shutdown sequence follow. x64 log errors 1, x86 log errors 3 (two
  baseline FilterChecker/SQLiteClient lines plus the plugin wrong-thread
  line). `audit_runner.py` gained `{future:<seconds>:<strftime>}` mp_entries
  placeholders, optional manifest `post_wait` and `no_gui_window` (P2 n/a).
  P4 remains pending.
- UpdateControl 1.9.1.999: P3 fixture uses default config (no
  UpdateControl.xml, CheckOnStart=true); process plugin Start() runs the
  Windows Update Agent COM search in a background thread. Runner `post_wait`
  25 s lets the search finish: both clean 1.39 clients log
  `UpdateControl: starting (MediaPortal 1.39 rebuild 1.9.1.999)` and
  `UpdateControl: 2 update(s) available (count=2)`. x64 log errors 0, x86
  baseline FilterChecker/SQLiteClient only. P4 remains pending.
- WorldNews 2.1.2: P3 fixture serves `audit/fixtures/WorldNews/news.xml`
  (RSS 2.0, 3 items) from a local `127.0.0.1:8765` HTTP server; MediaPortal.xml
  section WorldNews sets `feeds=FixtureFeed|http://127.0.0.1:8765/news.xml`,
  maxItems=50, showImages=no, mergeNews=yes, activeFeed=-1, refreshSeconds=0,
  viewMode=List. Opening window 7979 loads the feed on a worker thread; both
  clean 1.39 clients log `WorldNews: loaded 3 item(s), 0 error(s), merge=True,
  activeFeed=-1` and the screenshot shows the three fixture headlines. x64 log
  errors 0; x86 baseline FilterChecker/SQLiteClient only. P4 remains pending.
- CallerId: P3 fixture exercises the YAC listener on TCP 127.0.0.1:10629
  (package installs data/yac-area-codes.xml, 425 -> WA). New manifest
  `tcp_after` directive sends `@CALLYAC FixtureCaller~(425) 555-1212` after the
  plugin start line; both clean 1.39 clients log the INCOMING CALL banner,
  `Name: YAC FixtureCaller (wa)`, `Number: Call from (425) 555-1212 at HH:MM`
  and `Image: ` (no caller image). x64 log errors 0; x86 baseline
  FilterChecker/SQLiteClient only. P4 remains pending.
- MyPipes: P3 fixture in window 426144 (Titan skin myPipes.xml installed by the
  package). Default control 2 (New Game) receives ENTER, which starts level 1
  on a 3x2 pipe grid; a second ENTER rotates the selected pipe (Moves 1/5).
  The plugin stores state through cached MediaPortal.Profile.Settings, so
  manifest `graceful_exit` posts WM_CLOSE and MediaPortal's
  Settings.SaveCache() flushes `data/MyPipes.xml` on clean shutdown. Both clean
  1.39 clients assert MyPipes.xml level=1, status=1 (Running), moves=1 and six
  pipe states; logs show `Window: MyPipes.myPipes init` and `Main: Exiting`.
  Screenshots x64+x86 show Level 1, Moves 1/5 and the 3x2 pipe board. x64 log
  errors 0; x86 baseline FilterChecker/SQLiteClient only. Cosmetic observation:
  the package's Titan skin XML leaves `#header.label` unresolved (follow-up
  skin fix, not a functional blocker). P4 remains pending.
- WorldClock 2.0.2: P3 fixture opens window 7978 with no pre-seeded settings;
  WorldClockSettings.Load() creates the default profiles Home (0) and World
  (1). Keys after the window token: RIGHT (ACTION_MOVE_RIGHT) switches to
  profile World (activeProfile 1) and ENTER (ACTION_SELECT_ITEM) toggles
  ShowSeconds on that profile from true to false; both call MPSettings.Save().
  graceful_exit posts WM_CLOSE so MediaPortal Settings.SaveCache() flushes
  `data/MediaPortal.xml`. Both clean 1.39 clients assert section WorldClock
  activeProfile=1 and the base64 `profiles` payload decodes to
  `<Name>World</Name>` and `<ShowSeconds>false</ShowSeconds>`; logs show
  `Window: WorldClock.WorldClockWindow init` and `Main: Exiting`. Screenshots
  x64+x86 show the World profile (featured Berlin, six secondary clocks).
  x64 log errors 0; x86 baseline FilterChecker/SQLiteClient only. P4 remains
  pending.
- WorldPlaces 2.1.7: P3 fixture copies two labeled 640x360 fixture images
  (`audit/fixtures/WorldPlaces/webcam_one.png`, `webcam_two.jpg`) to work
  `fixture_webcams`; MediaPortal.xml section WorldPlaces carries the manual
  `webcams` JSON with two entries whose ImageUrl are cwd-relative
  `fixture_webcams/webcam_one.png` and `webcam_two.jpg` (WorldPlacesLoader
  returns File.Exists(url) directly), jsonEndpoint empty, showMap=no,
  refreshSeconds=0, viewMode=Images, facadeLayout=SmallIcons. Opening window
  7981 loads on a worker thread; both clean 1.39 clients log `WorldPlaces:
  loaded 2 webcam(s), 0 error(s), source=manual`, `WorldPlaces: facade items=2
  layout=SmallIcons` and `WorldPlaces: focus moved to facade 50 after first
  load (2 items, SmallIcons)`. Screenshots x64+x86 show 2 Webcams, both
  fixture tiles and the selected preview FIXTURE WEBCAM ONE with Fixture One
  metadata. x64 log errors 0; x86 baseline FilterChecker/SQLiteClient only.
  P4 remains pending.
- WorldWeather 1.3.1.999: P3 fixture (`audit/fixtures/WorldWeather/WorldWeather.xml`)
  copies to work `data/WorldWeather.xml` and configures one location FixtureCity
  at 52.52/13.41 with the Open-Meteo provider (Enabled=true, RefreshMinutes=1440).
  Opening window 7977 logs `WorldWeather: Init (window 7977, skin loaded=True,
  locations=1, enabled=True, active=0)`; the 2 s timer refresh logs
  `WorldWeather: fetching weather for FixtureCity (52,52, 13,41) from Open-Meteo`
  and `WorldWeather: published FixtureCity (Open-Meteo): 8°C, Overcast, wind
  6 km/h, pressure 1014 hPa, humidity 85%, icon 26; hours=16 days=7` in both
  clean clients. Keys RIGHT (view Image), RIGHT (view Astronomy), DOWN
  (condition view Graphic) log the corresponding view switches. Screenshots
  x64+x86 show the Titan My Weather header with FixtureCity, DE (Titan content
  panels not evaluated here, P4 pending). x64 log errors 0; x86 baseline
  FilterChecker/SQLiteClient only. P4 remains pending.
- Frustration: P3 fixture PASS x64+x86. Opening window 32647501 with the
  package's Titan skin, keys DOWN x3 move from defaultcontrol 2 to the Player 3
  button, ENTER opens the player menu (GUIDialogMenu 2012), DOWN x2 selects
  Computer and ENTER applies it and calls SaveSettings (boolDiced=false skips
  the Yes/No prompt). After graceful WM_CLOSE shutdown `data/MediaPortal.xml`
  section MyFrustration has Player1Type=1, Player2Type=2, Player3Type=2 and
  Player1Name=Player 1 (default Player3Type was 0). Logs show route/unroute
  GUIDialogMenu:2012 and `Main: Exiting`; screenshots x64+x86 show the
  3: Yellow/Computer row highlighted. Runner keys phase now parks the pointer
  in the non-client title-bar area so a resting cursor cannot hover-focus
  another control. x64 log errors 0; x86 log errors 2 baseline only
  (FilterChecker TsReader, SQLiteClient MusicDatabase query). Cosmetic
  observation: package Titan XML shows unresolved `#header.label` (follow-up
  skin fix, not functional). P4 remains pending.
- Translator 1.0.0.999: P3 fixture PASS x64+x86. Opening window 4756 with the
  package's Titan skin (defaultcontrol 47561 Translate); DOWN x2 focuses the
  source-language selectbutton (47563), RIGHT switches Englisch -> Deutsch and
  the select-mode auto-confirm sends GUI_MSG_CLICKED, so the plugin calls
  MPSettings.SetValue("myTranslator", "DictCC#SourceLang", "Deutsch"); DOWN
  focuses the target-language selectbutton (47564), RIGHT switches Deutsch ->
  Englisch and auto-confirms, saving "DictCC#TargetLang"="Englisch". After
  graceful WM_CLOSE shutdown `data/MediaPortal.xml` section myTranslator has
  provider=DictCC, DictCC#SourceLang=Deutsch and DictCC#TargetLang=Englisch;
  screenshots x64+x86 show from=Deutsch and to=Englisch. x64 log errors 0;
  x86 log errors 2 baseline only (FilterChecker TsReader, SQLiteClient
  MusicDatabase query). P4 remains pending.
- ShowTimes 1.5.7: P3 fixture PASS x64+x86 and P2 corrected from an invalid
  Titan screenshot to a rendered DefaultWideHD window. The package ships
  ShowTimesGUI.xml only for [DEFAULT]/DefaultWideHD/Apollo/Backdrop/
  PureVisionHD, so the earlier Titan run showed `Missing or invalid file
  ...\skin\Titan\ShowTimesGUI.xml` while its log token still marked P2 pass.
  `audit_runner.py` now accepts manifest `skin` (default Titan) and `env`
  (with {work} substitution, used to point TEMP/TMP at the work dir so
  Path.GetTempPath resolves the seeded ScheduleStore cache). Fixture
  (audit/fixtures/ShowTimes/cache/fa73cdac...json, key = sha1 of
  `serpapi|Fixture Cinema|Fixture City|Fixture Cinema showtimes`) holds one
  day with two movies and FetchedAt 9999-12-31, which passes the plugin's
  age check; MediaPortal.xml section ShowTimes sets the cinemas JSON, plain
  apiKey fixture-key (migrated to DPAPI on load), no TMDB/OMDb/Fanart keys.
  Window 7111992 logs controls list=True facade=False details=True,
  `using disk cache for Fixture - Fixture Cinema` and `2 entries, error=`;
  screenshots show both fixture movies and details `2D: 14:00, 17:30`.
  x64 log errors 6, x86 8 — all six overlay type errors come from the bundled
  DefaultWideHD videoOverlay/musicOverlay XML and were reproduced 1:1 in a
  stock audit-base-x64 DefaultWideHD run opening built-in Settings window 4;
  x86 adds the two baseline FilterChecker/SQLiteClient lines. P4 pending.
- MailTip 2.1.0: P3 fixture PASS x64+x86. `audit/fixtures/MailTip/mock_pop3.py`
  serves three RFC822 fixture messages over POP3 on 127.0.0.1:11099
  (USER/PASS/STAT/LIST/RETR, no TLS); MediaPortal.xml section MailTip sets the
  accounts JSON (Protocol POP3, Host 127.0.0.1, Port 11099, UseSsl=false, User
  fixture, MaxMessages 25, DownloadAttachments=false), activeAccount=0,
  refreshSeconds=5, sortOrder=DateDesc, filter=All. Opening window 7970 loads
  the mailbox on a worker thread; both clean clients log `MailTip: loaded 3
  message(s) from 127.0.0.1`, screenshots show Fixture Mailbox with Fixture
  Mail One/Two/Three and the selected message body. x64 log errors 0; x86 log
  errors 2 baseline only (FilterChecker TsReader, SQLiteClient MusicDatabase
  query). P4 pending.
- MyMenu (1.5.0.0 package): P3 fixture PASS x64+x86.
  `audit/fixtures/MyMenu/myMenu.xml` is copied to `data/myMenu.xml` (Config.Dir.Config=10,
  template with `{work}`) and holds a root `showMenu` action with KeyChar=77
  (M) and one child `executeCommand` action starting
  `C:\Windows\System32\cmd.exe` with `/C echo mymenu-ok>{work}\mymenu_marker.txt`
  hidden. Opening window 5678 loads the plugin (Init parses the first action
  and hooks GUIGraphicsContext.OnNewAction) and logs `Window: MyMenu.MyMenu init`;
  posting key M routes `MyMenu.MyMenu:5678->MediaPortal.Dialogs.GUIDialogMenu:2012`,
  ENTER selects Fixture Command, unroutes and creates `mymenu_marker.txt`
  containing `mymenu-ok`; screenshots show the Fixture Menu dialog with
  `1 Fixture Command`. x64 log errors 0; x86 log errors 2 baseline only
  (FilterChecker TsReader, SQLiteClient MusicDatabase query). `audit_runner.py`
  now maps character keys and posts WM_CHAR for them (a synthetic WM_KEYDOWN
  without scan code did not produce WinForms KeyPress/ACTION_KEY_PRESSED).
  XmlParseur does not copy keyChar for executeCommand/activateWindow, so the
  root action must be showMenu (a root executeCommand threw int.Parse(null) in
  Init). P4 pending.
- AndroidRemote (0.2.4.0 package): P3 fixture PASS x64+x86. `mp_entries`
  sets MediaPortal.xml section android server=127.0.0.1, port=18200; plugin
  Start() logs `Android remote | Start server` and `Android remote | Command
  controler 127.0.0.1:18200 is running`. `audit_runner.py` tcp_after now reads
  the socket reply (new manifest step `assert_tcp_contains`, and the wait loop
  keeps pending tcp senders from being skipped when wait tokens are already
  present); GET /info returns HTTP 200 Ok with `<Info><ServerVersion>0.2.4.0
  </ServerVersion><ComputerName>GEREON-PC</ComputerName></Info>`. x64 log
  errors 0; x86 log errors 2 baseline only (FilterChecker TsReader, SQLiteClient
  MusicDatabase query). P4 pending.
- GUIWikipedia (1.39.0.6 package): P3 fixture PASS x64+x86.
  `audit/fixtures/GUIWikipedia/wikipedia.xml` replaces `data/wikipedia.xml`
  and points the English site URL at `http://127.0.0.1:8766/wiki/Special:Export/`;
  `audit/fixtures/GUIWikipedia/wiki_server.py` serves a MediaWiki Special:Export
  document for any path. Window 4711 has the Search button (10) focused;
  ENTER opens the stdKeyboard dialog (1002, Done key selected), character
  keys posted as WM_CHAR type FIXTURE and ENTER presses the selected Done
  key. Both clients log `Wikipedia: Searchterm gotten from OSD keyboard:
  FIXTURE`, `Wikipedia: Language set to English.`, `Wikipedia: Trying to get
  following URL: http://127.0.0.1:8766/wiki/Special:Export/FIXTURE`,
  `Wikipedia: Success! Downloaded all data.`, `Wikipedia: Unparsed string
  extracted.` and `Wikipedia: Finished parsing.`; the server log records one
  GET /wiki/Special:Export/FIXTURE per run and the screenshots show the
  fixture article text. x64 log errors 0; x86 log errors 2 baseline only.
  P4 pending.
- mp-transmission (mptransmission.mpe1): P3 fixture PASS x64+x86.
  `audit/fixtures/mp_transmission/mock_transmission.py` serves Transmission
  RPC on 127.0.0.1:19091 (409 X-Transmission-Session-Id handshake,
  session-stats, torrent-get returning Fixture Torrent One at 50.00%);
  MediaPortal.xml section mptransmission sets hostname/port/authentication
  False/refreshRate 5 Seconds/username/encrypted password. Window 56345
  populates listcontrol 5 after the first timer tick; ENTER opens torrent
  details window 56348. Both clients log the window init lines, the mock
  request log records session-stats 409 then 200 and torrent-get 200, and
  the screenshots show Name Fixture Torrent One, ETA 5min 0s, Download
  100.00 KB/s, Upload 20.00 KB/s, Size 1.00 MB, Peers 1, Seeds 2, Progress
  50.00%. x64 log errors 0; x86 log errors 2 baseline only. P4 pending.
- Connect4 (Connect4.mpe1): P3 fixture PASS x64+x86. Window 22031969 key
  sequence ENTER (New Game / Neues Spiel), RIGHT (column focus) and ENTER
  (drop) is driven through the running client; `assert_png_regions` samples
  the board cells in the 1952x1148 screenshots and verifies the yellow
  Player 1 disc in bottom row column 2 (mean 228,218,104 vs 239,236,102)
  and the red computer disc in bottom row column 4 (mean 210.5,68.1,70.7
  vs 219,69,71); the screenshots also show `Runde: 1` and `Spieler 1`.
  x64 log errors 0; x86 log errors 2 baseline only. The packaged Titan
  skin XML is the old Blue3wide layout (font16/font12 fallback warnings,
  unresolved #header.label, 1366x768 coordinates upper-left at 1080p) —
  cosmetic skin follow-up, P4 pending.
- Yahtzee (Yahtzee.mpe1): P3 fixture PASS x64+x86. Window 22031923 key
  sequence DOWN x4 (Wuerfel, id 6) + ENTER rolls the five dice (x64
  1,4,3,3,5; x86 1,6,4,2,2) and updates the status to `Wurf 2 von 3`;
  DOWN + ENTER on Gib mir einen Tip (id 7) opens GUIDialogText 7900 with
  the computed hint (`Beste Kombination: halte 345`, `Berechneter
  Endwert: 233` on x64; `halte 22`, `Berechneter Endwert: 231` on x86).
  Both clients log the window init, the route line and the dialog init.
  x64 log errors 0; x86 log errors 2 baseline only. The packaged Titan
  skin XML shows the unresolved #header.label placeholder and keeps the
  old 1280x720 layout in the upper-left at 1080p — cosmetic skin
  follow-up, P4 pending.
- mpNZB (mpNZB-1.5.5.999-MP139.mpe1): P3 fixture PASS x64+x86.
  `audit/fixtures/mpNZB/mpNZB.xml` (sections #Plugin/#Client/#Sites) copied
  to data/mpNZB.xml points the SABnzbd client at 127.0.0.1:19100 with APIKey
  fixturekey; `audit/fixtures/mpNZB/mock_sabnzbd.py` serves /sabnzbd/api for
  mode=version (4.3.2), qstatus, queue (Fixture.Job.One.nzb Downloading 50%,
  Fixture.Job.Two.nzb Paused 25%), history (Fixture.History.One Completed,
  Fixture.History.Two Failed) and pause/resume. Window 3847 loads the queue
  on OnPageLoad; keys LEFT + DOWN x4 focus History (id 7) and ENTER loads the
  history list. Both clean clients log `Window: mpNZB.mpNZB init`; the mock
  request log records version/qstatus/queue/history at status 200; screenshots
  show History Loaded, Fixture.History.One/Completed, Fixture.History.Two/
  Failed and the queue stats (Downloading, 1.234,56 KB/s, 1.100,00 /
  1.800,00 MB, Count 2, 123,45 GB, 456,78 GB, ETA 0:05:30). x64 log errors 0;
  x86 log errors 2 baseline only. P4 pending.
- VeraControl (VeraControl.mpe1): P3 fixture PASS x64+x86.
  `audit/fixtures/VeraControl/mock_vera.py` serves the Vera Luup HTTP endpoint
  on 127.0.0.1:13480 (/data_request?id=lu_sdata&output_format=xml and
  ?id=lu_action); mp_entries configures MediaPortal.xml section veracontroller
  for one box (ipaddress_00=127.0.0.1, portnumber_00=13480, connectiontype_00=1
  LocalOnly, serialnumber_00=1001, name_00=Fixture Vera). The lu_sdata XML
  returns Fixture Section, rooms Fixture Living/Fixture Bedroom, scene Fixture
  Scene and devices Fixture Lamp (switch, status=1), Fixture Dimmer (level=50)
  and Fixture Temp (21 C). Window 1972 loads the rooms list; keys DOWN select
  Fixture Living (AutoSelectRoom fills the devices list), RIGHT focus the right
  list, DOWN select Fixture Lamp, ENTER open device control dialog 1973, LEFT
  focus the Off button and ENTER send the Vera lu_action SetTarget
  newTargetValue=0 for DeviceNum=10. Both clean clients log `Window:
  VeraControl.VeraControl init`; the mock request log records the lu_sdata
  full=1 response and the lu_action SetTarget status 200; screenshots show the
  Fixture Living dialog for Fixture Lamp with Off/On buttons. x64 log errors 2
  and x86 log errors 4 are the plugin baseline `No translation found for id
  101972/101973` (package ships no language strings for its window titles) plus
  the x86 baseline FilterChecker/SQLiteClient messages. P4 pending.
- VolumeControl 1.0.2 (VolumeControl-1.0.2.mpe1): P3 fixture PASS x64+x86 and
  package rebuilt. Fixture `audit/fixtures/VolumeControl/run_volumecontrol.py` sets
  the Windows master volume endpoint to 40% unmuted via volprobe.exe, runs window
  3362 and checks the endpoint readback after keys UP, UP, RIGHT, ENTER (expected
  level=62 muted=yes). First run of 1.0.1 stopped at level=50: a debug build showed
  VolumeControlWindow.OnAction received exactly one ACTION_MOVE_UP; the window XML
  has labels only (GUILabelControl.CanFocus false), so after the MOVE_UP
  GUIWindowManager.OnAction invoked the overlay focus path and GUITopbar.ShouldFocus
  (MOVE_UP) focused the topbar, which then swallowed all following LEFT/RIGHT/UP/
  DOWN/SELECT actions (ENTER even triggered ShowPreviousWindow). 1.0.2 overrides
  GetFocusControlId to return 5 (volume label), keeping focus handling inside the
  window without touching any skin XML. Rebuilt DLL 1.0.2.0, MPE1 cloned from 1.0.1
  with version 1.0.2.0 and Force to uninstall on update = no, preflight PASS x64+x86;
  both clean clients log window init and readback level=62 muted=yes; x64 log errors
  0, x86 baseline FilterChecker/SQLiteClient only. README/SKINNING skin list also
  corrected (Backdrop, Titan, Apollo + generic fallback). P4 pending.
- APODPlugin 1.0.7.3 (APODPlugin-1.0.7.3.mpe1): P2 corrected and P3 fixture PASS x64+x86.
  1.0.7.2 shipped skin files for Backdrop/DefaultWide/Default and a generic fallback, but
  none for Titan (the default 1.39 skin); Load() failed there, the window opened without
  controls (a debug build logged all SkinControl fields null) and
  downloader_onDownloadComplete threw NullReferenceException, so the earlier token-only
  P2 pass was withdrawn. 1.0.7.3 adds Skins/Titan/APODPlugin.xml (1920x1080, controls
  2/3/4/5/6, Titan fonts and stock button textures), installs it to
  %Skin%\Titan\APODPlugin.xml and updates the README/SKINNING layout list. Fixture
  redirects TEMP/TMP to {work}\temp: window 3355 loads the live NASA APOD feed, writes
  apod0.jpg, key LEFT advances to entry 2 and writes apod1.jpg; steps assert both files
  and the listing, screenshots show the Geminids title over the image. x64 log errors 0,
  x86 baseline FilterChecker/SQLiteClient only. Release v1.0.7.3 published (mpe1, AnyCPU
  zip, sha256 sidecars). P4 pending.
- BingImage 1.0.6 (BingImage-1.0.6.mpe1): P3 fixture PASS x64+x86. MediaPortal.xml section
  BingImage sets market de-DE, archiveFolder {work}\bing_archive and showInfo no;
  TEMP/TMP point at the work dir so the download cache stays inside the run. Window 3356
  loads the live Bing HPImageArchive feed (8 images) in OnPageLoad. Runner gained a
  KEYR key that posts WM_KEYDOWN VK_R (WM_CHAR alone only reached ACTION_KEY_PRESSED, not
  the keymap action), so keymap r -> ACTION_RECORD id 89 reaches
  BingImageWindow.ArchiveCurrent; assert_cmd_regex now substitutes {work}. Steps assert
  window init, the archive directory listing with <startdate>_de-DE.jpg and
  <startdate>_de-DE.txt and the metadata text (Bing Image of the Day / Date / Market:
  de-DE / Title); screenshots show the GUIDialogOK Bing Image. x64 log errors 0, x86
  baseline FilterChecker/SQLiteClient only. P4 pending.
- MyPrograms 1.0.1.999: P2 corrected from PASS to blocked.
  window ID 1206 (ProgramInfo dialog GUIFileInfo) and its screenshot showed
  `Missing or invalid file: ...DialogFileInfo.xml`; actual main window ID 3
  (GUIPrograms) logs its init line but OnPageLoad throws
  NullReferenceException in WindowPluginBase.InitLayoutSelections() and
  Render throws in RefreshThumbnail because stock 1.39 skins Titan and
  DefaultWideHD ship no myprograms.xml and the package ships no 1.39 skin
  files. Probe fixture (audit/fixtures/MyPrograms/make_db.py, one APPEXEC
  marker app) loads the DB but cannot render/launch; P2/P3/P4 remain blocked.
- MyHexxagon (Hexxagon.mpe1): P2 corrected from PASS to blocked. The archived
  x64 and x86 screenshots (audit/runs/myhexxagon-x64.png, -x86.png) show the
  MediaPortal error page `Missing or invalid file:
  ...\data\skin\Titan\MyHexxagon.xml`, not a rendered game. The package ships
  skin files only for Blue3 and Blue3wide, which the 1.39 baselines do not
  contain (only DefaultWideHD and Titan). The earlier pass was based on the
  `Window: Hexxagon.HexxagonGUI init` token alone. P2/P3/P4 remain blocked
  until 1.39 skin XML is shipped or supplied.

## Integrity rules applied

- A plugin is not declared functional without execution evidence.
- Skins and editor components are not stripped or artificially reduced to obtain a
  green preflight. Full skin packages remain in place; missing plugin support is
  recorded as blocked/dependency work.
- Temporary trial packages and failed metadata guesses were removed and are not
  published.

## Reproduce

Run `python audit_report.py` from `mp-tools` after manifest updates; see
`AUDIT-REPORT.md`, `status.json`, `manifests/`, `collisions.md`,
`skin_coverage.md`, `p0_dependencies.md`, `p0_repair_plan.md`, and `runs/` for
per-package evidence.

## Deferred work

1. Resolve the remaining 17 P0 dependency/version cases (bundle compatible
   dependencies or update the package/reference). The 17 rows are listed in
   `p0_failures.md` / `p0_dependencies.md` (regenerated from manifest evidence);
   they stay P0 fail on a clean single-package target and are not forced green
   by dropping features or editor components.
2. P3/P4 blocked for 16 packages: backupsettings, cecremote, fanarthandler, hebrewsubtitledownloader,
   movpicnfo, mytvniveauchecker, subcentral, wifimanager (P0 pass; hardware, elevation GUI, external
   sites, live TV or external accounts) and centralizeddatabase, downloadcentral, imdbplus,
   mp_tvseries, mytorrents, trailers, trakt, watchedsynchronizer (P0 fail: plugin fails to load or
   initialize on the clean target because optional plugin assemblies are missing, or needs a Trakt
   account/TVDB database). WifiRemote and LatestMediaHandler left the blocked list on 2026-12-19
   (P1+P3+P4 pass x64+x86).
   NetworkDriveReconnector and Backdrop cover the negative path only.
3. P2 blocked for 7 packages (centralizeddatabase, downloadcentral, imdbplus, mp_tvseries,
   mytorrents, trailers, wifimanager): the window plugin fails to initialize on the clean target
   (centralizeddatabase, downloadcentral, imdbplus), ships no 1.39 skin file (mp_tvseries,
   mytorrents, trailers), or needs a wireless adapter (wifimanager).
4. P4 skin/integration matrix is done (82 pass / 16 blocked, `audit/p4/`); the
   24 cross-package conflicts are documented in `collisions.md` and
   `audit/p4/README.md`, no skins trimmed.

- 2026-12-19 03:35 - P4 collision follow-up: TitanExtended 5.0.1.7 package fix - removed 27 older copies of stock Titan 1.39 files (settings.xml, settings.menu.xml, 25 Media images) that 5.0.1.6 installed over the 1.39 Titan skin; clean clients P3 pass x64+x86 (177 files, theme DWHD Home, BasicHome render, x64 log errors 0, x86 baseline only), full clients rebuilt with 5.0.1.7 and Titan re-run x64+x86 (stock settings files preserved); release v5.0.1.7 published.
