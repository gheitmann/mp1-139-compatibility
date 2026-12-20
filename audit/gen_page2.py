# -*- coding: utf-8 -*-
"""Builds the compatibility page (English) from repository data + assessment.

    python gen_page2.py entries.csv skindata.csv page.md
"""
import csv
from datetime import datetime
import html
import json
import os
import re
from blocked_notes import BLOCKED_NOTES
import sys
import urllib.request

TOKEN = open(r"C:\OpenCode\.secrets\github.token").read().strip()


def norm(s):
    s = html.unescape(s).lower()
    s = re.sub(r"\b(1080|hd|skin|plugin|for|the|mediaportal|widescreen|version)\b", " ", s)
    return re.sub(r"[^a-z0-9]", "", s)


def gh(path):
    req = urllib.request.Request("https://api.github.com/" + path,
                                 headers={"Authorization": "token " + TOKEN,
                                          "Accept": "application/vnd.github+json",
                                          "User-Agent": "mp-page"})
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            d = json.loads(r.read().decode("utf-8", "replace"))
    except Exception as e:
        print("GitHub error:", path, e)
        return []
    if isinstance(d, dict):
        d = [d]
    return [(x["name"], x["full_name"], x.get("pushed_at", "")[:10], x.get("archived", False)) for x in d]


REPOS = gh("orgs/Mediaportal-Plugin-Team/repos?per_page=100") + \
        gh("users/gheitmann/repos?per_page=100&sort=pushed")

# category: run | build | none | S | M | blocked-nosource | blocked-service | blocked-native
STATUS = {
    "My Lyrics": ("run", "-", "2.2.2.311, x86 and x64 verified"),
    "IMDb+": ("run", "-", "2.1.0.581, needs Moving Pictures"),
    "MP-TVSeries": ("run", "-", "4.5.1.999 (port of master 4.5.1.764), x86 and x64 verified"),
    "Trakt": ("run", "S", "6.0.7.999 (based on 6.0.7.466), loads in x86 and x64"),
    "Moving Pictures": ("run", "S", "1.9.0.1 (upstream master), loads in x86 and x64"),
    "Trailers": ("run", "-", "1.3.5.126, needs OnlineVideos"),
    "Fanart Handler": ("run", "-", "4.0.5.999: upstream source andrewjswan/mediaportal-fanart-handler"),
    "Latest Media Handler": ("run", "-", "2.5.0.2026: upstream source andrewjswan/mediaportal-latest-media-handler"),
    "WifiRemote": ("run", "-", "0.8.5.2026: upstream source andrewjswan/WifiRemote"),
    "MyShares": ("run", "-", "0.1.1.0"),
    "MyMenu": ("run", "-", "1.5.0.0"),
    "MySleepTimer": ("run", "-", "2.0.3.0"),
    "Audio Switcher": ("run", "-", "1.1.3.5, ships its two AudioApi assemblies"),
    "Video Background Auto Switcher": ("run", "-", "1.0.5.1"),
    "OnlineVideos": ("run", "-", "2.9.2, required by Trailers"),
    "World Clock": ("run", "-", "2.0.0, clean-room rebuild"),
    "World News": ("run", "-", "2.1.0"),
    "World Places": ("run", "-", "2.1.5, webcam source is dead"),
    "Volume Control": ("run", "-", "1.0.1"),
    "VoiceMemo": ("run", "-", "1.0.1"),
    "HTPCInfo": ("run", "-", "2.0.9 (all 64 strings in 12 languages: 1.x templates plus completed/missing translations incl. rewritten Greek, MediaPortal gui/language selection; x64 verified en/de/fr/el)"),
    "Bing Image": ("run", "-", "own port"),
    "MailTip": ("run", "-", "own port"),
    "MediaTip": ("run", "-", "own port"),
    "Power Control": ("run", "-", "own port"),
    "Screen Control": ("run", "-", "own port"),
    "Sleep Control": ("run", "-", "own port"),
    "ShowTimes": ("run", "-", "own port"),
    "APOD": ("run", "-", "own port"),
    "GUIWikipedia": ("run", "-", "own port"),
    "Extensions": ("run", "-", "MPEI 1.6.0.8"),
    "LogoManager": ("run", "-", "own port"),
    "Ares": ("run", "-", "1.4.0.999 skin+AresPlugin (fonts/textures/paths fixed), x86 and x64 verified"),
    "TVServerKodi": ("run", "-", "official v1.25.0.143 (x86/x64): verified in the real TV Server 1.39 x64: loads, starts (Start listening on port 9596), clean stop"),
    "Schedules Direct": ("run", "-", "official v1.13.0.41 / plugin 1.11.0.2: verified in the real TV Server 1.39 x64: loads, starts (creates its settings rows), clean stop; live guide download untested (no account)"),
    "TV-Movie EPG Import++": ("run", "-", "official v1.7.0.84 (x86/x64, Aug 2025): verified in the real TV Server 1.39 x64: loads, starts (started all; enrichEPG 1.6.4.1), clean stop"),
    "Global Music Search": ("run", "-", "2.1.0.12 (official release), loads in x86 and x64"),
    "MultiShortcut": ("run", "-", "2.7.0.0 (ISetupForm cast fix), x86 and x64 verified"),
    "InfoService": ("run", "-", "1.9.0.81 (official release), loads in x86 and x64"),
    "SubCentral": ("run", "-", "1.2.7.999 (SubtitleDownloader 3.1.4, NLog merge), x86 and x64 verified"),
    "Subtitle Downloader": ("run", "-", "3.2.0.999 (net40 AnyCPU merged DLL, upstream extension id): x64+x86 runtime test - factory lists 5 providers, TvSubtitles episode search + SaveSubtitle downloads .srt 21 KB; Subdl/OpenSubtitles 403, Podnapisi DNS dead, MovieSubtitles site error (external); MPE1"),
    "PowerScheduler++": ("none", "0", "part of the MediaPortal core since 1.5"),
    "World Weather Lite": ("none", "0", "ships with the 1.39 x64 setup (AnyCPU)"),
    "World Weather Lite (SharpDX)": ("run", "0", "1.3.4 (x64, SharpDX): loads in the 1.39 x64 client (file version 1.3.4.0, 1213 ms); its source repo epbk/MediaPortal-1-Plugins is 404, but the binary is unobfuscated (60 readable types, ILSpy-recoverable); installs HtmlAgilityPack 1.11.46 into %Base%"),
    "HTPCInfo Gauge Image Creator": ("none", "0", "standalone EXE, no MediaPortal binding"),
    "MPTagThat": ("none", "0", "standalone tool, not an MP plugin"),
    "HTPCInfo TVServer Monitor": ("none", "0", "its job is done by HTPCInfo 2.x"),
    "MovPicNFO": ("run", "-", "1.6.0.999 (x86, standalone tool, needs admin), build and start verified on 1.39"),
    "EPG Cleaner & Schedule Repair": ("run", "S-M", "1.0.3.999 clean-room rebuild (CompatibleVersion attribute added); verified in the real TV Server 1.39 x64: loads, starts (event hook), clean stop"),
    "ComSkip Monitored": ("run", "S", "1.0.2.999 clean-room rebuild (baseline skips old recordings, missing-exe log throttled, CompatibleVersion); verified in the real TV Server 1.39 x64: loads, starts, clean stop"),
    "SkinInfo": ("run", "-", "1.0.0 (official release by PBK, AnyCPU), loads in x86 and x64"),
    "NetworkDriveReconnector": ("run", "-", "0.5.999 clean-room rebuild (WNetAddConnection2, setup dialog), x86 and x64 verified"),
    "Update Control": ("run", "-", "1.9.1.999 clean-room rebuild (Windows Update Agent query, skin properties), x86 and x64 verified"),
    "MyPrograms": ("run", "-", "1.0.1.999 (port of 1.0.1.0; Common.GUIPlugins, SharpDX), x86 and x64 verified"),
    "Intelligent Frame Correction": ("run", "-", "2.0.4.999 (DirectX-using entfernt, AnyCPU), x86 and x64 verified"),
    "World Weather": ("run", "S-M", "clean-room successor World Weather (SharpDX) 1.3.1.999 (Open-Meteo default, optional OpenWeatherMap with own API key; window 7977; forecast incl. hourly trend icons, images, feeds, astronomy, calendar, 5-year history incl. hourly pressure/humidity, charts dark/light, en/de); x86/x64 verified"),
    "mpNZB": ("run", "-", "1.5.5.999 (AnyCPU build, destinations fixed), x86 and x64 verified; bundled sites are from 2013"),
    "TVWishList": ("run", "M", "1.4.6.999: client loads in x86/x64; TV Server DLL verified in the real TV Server 1.39 x64; fixed stop hang (pipe Connect(500), AnyCPU)"),
    "TsBufferExtractor": ("run", "M", "0.6.2.999: verified in the real TV Server 1.39 x64: loads, starts, HTTP channel port 9998 open, clean stop"),
    "MPCleaner": ("run", "-", "1.1.2.0 (1.39 port; optional-dependency handling fixed), x86 and x64 verified"),
    "RadioTime": ("run", "-", "0.7.0.999: port of 0.7.0.0 (CompatibleVersion, BASS ns), x86 and x64 verified; upstream source andrewjswan/mediaportal-tunein"),
    "My Films": ("run", "L", "6.1.2.999 (NLog 1.0, MediaInfoWrapper, WScript.Shell late binding), x86 and x64 verified"),
    "TVAnytime": ("blocked-nosource", "L", "no source, x86 SQLite plus IMDb scraping"),
    "WTV Organizer": ("blocked-nosource", "L", "no source, TheTVDB v1 gone"),
    "Media Slayer": ("blocked-nosource", "L", "no source, encoder orchestration"),
    "BrowseTheWeb": ("blocked-service", "L", "GeckoFX 45 is 32-bit only"),
    "MyVideoRedo": ("blocked-service", "L", "VideoReDo discontinued"),
    "My Anime 3": ("blocked-service", "L", "repository archived, Shoko and TVDB v1"),
    "Clickfinder ProgramGuide": ("run", "-", "1.6.4.999 (AnyCPU VB port of 1.6.4.0; old Jet code was dead upstream, no native 32-bit dependency; x64/x86 client load verified; needs TV Movie EPG Import++ data (TvMovieProgram table) for guide entries; MPE1, optional legacy skins)"),
    "Burner": ("blocked-native", "L", "madlldlib, MediaInfo and Cygwin DLLs in-process"),
    'mvCentral': ('run', 'M', '1.0.8.999: fork andrewjswan/mvcentral rebuilt AnyCPU against 1.39 (0 errors); CompatibleVersion 1.39.0.0; $WCREV$ set 999; xmp2 config source fixed and bundled NLog removed (1.39 base provides NLog 1.0.0.505); clean MPE1 2,668,039 B (62 files, Titan skin, Cornerstone deps); preflight PASS; x64 client smoke PASS; x64 Titan window renders mvCentral | Artists with Empty DB status; GUIDialogOK null checks added; release gheitmann/mvCentral v1.0.8.999; populated scan/playback not tested; x86 smoke blocked by pre-existing MovingPictures Lucene.Net issue'),
    'CECRemote': ('run', 'M', '1.0.0.999: fork andrewjswan/CECRemote rebuilt AnyCPU against 1.39 (0 errors); CompatibleVersion 1.39.0.0; $WCREV$ set 999; clean MPE1 1,036,674 B with platform-conditioned x64/x86 LibCecSharp.dll and cec.dll in Plugins\process\LibCecSharp plus InputDeviceMappings XML; preflight PASS; x64 and x86 client smoke PASS; process loads and starts; release gheitmann/CECRemote v1.0.0.999; physical USB-CEC adapter/TV not tested'),
    "AtmoLight": ("run", "-", "1.18.6.999 AnyCPU + Core 3.0.1.0: SharpDX.Direct3D9 frame capture replaces Managed DirectX/SlimDX and native AtmoDXUtil.dll; x64+x86 client loads and starts (AtmoLight 1.18.6.999, Core 3.0.1.0, API receiver started); capture path needs playback/LED target; MPE1"),
    "World Weather (original)": ("blocked-nosource", "L", "binary only, no repository anywhere"),
    # cache assessment of all repository plugin entries (15 Dec 2026)
    'Android Remote': ('run', 'S', '0.2.4.0: SVN AndroidRemote; process plugin AndroidServer starts in x64 and x86; TCP listener verified on 127.0.0.1:8200; stale VLC manifest entries removed; release gheitmann/AndroidRemote v0.2.4.0 (MPE1 32,614 B + SHA256) passes preflight and client smoke'),
    'Canadian Weather Using Environment Canada Content': ('blocked-service', 'L', 'Environment Canada feed URL dd.weatheroffice.ec.gc.ca retired and replaced by a different API; SVN source has no skin XML; not ported'),
    'CentralizedDatabase': ('run', 'M', '0.6.0.999: SVN trunk rebuilt x64 AnyCPU (0 errors) against 1.39; recovered missing PNG resources; refs Cornerstone/MovingPictures/MP-TVSeries; removed obsolete Plugins.LoadedPlugins/ItemTag scan, renamed conflicting TimeoutAfter, guarded null mConfiguration on fresh install; hand-built clean MPE1 45,630 B (3 files: DLL + de/en-US) preflight PASS; x64 client smoke PASS; live SyncFolder test loaded SyncObject, copied sync_test.txt (30 B) to destination and started worker thread; release gheitmann/CentralizedDatabase v0.6.0.999; DB-file sync and playback watched-event flow not tested; WinForms setup dialog not visually exercised'),
    'Connect 4': ('run', 'S', '0.4.1.0: SVN Connect4; 16 missing skin/media/sound assets recovered; duplicate skin control ids and togglebutton->checkbutton fixed (old UpdateButtonStates NRE gone); clean MPE1 with Titan skin assets; window 22031969 opens with 7x6 board and controls in x64 Titan client; release gheitmann/Connect4 v0.4.1.0 (MPE1 53,257 B + SHA256) passes preflight and client smoke'),
    'FRITZ!Box Manager': ('run', 'S', '1.0.0.0: SVN FritzBox; rebuilt x64 (CompatibleVersion 1.39.0.0); recovered 9 Titan media files; clean MPE1 1,635,267 B (23 files) with Titan skin/language/media; removed bundled Dialogs.dll because MPEMaker hangs on that destination; window 464554871 opens and renders Titan layout in x64 client (no router configured; [missing label] placeholder); release gheitmann/FritzBox v1.0.0.0 passes preflight and smoke'),
    'Frustration': ('run', 'S', '0.3.0.0: SVN Frustration; 36 missing skin/media/sound assets recovered; duplicate skin control ids and togglebutton->checkbutton fixed; clean MPE1 with Titan skin assets; window 32647501 opens with Ludo board, dice and controls in x64 Titan client; release gheitmann/Frustration v0.3.0.0 (MPE1 139,386 B + SHA256) passes preflight and client smoke'),
    'Hexxagon': ('run', 'S', '0.4.1.0: SVN MyHexxagon; 40 missing skin/media/sound files recovered from SVN; duplicate skin control ids fixed; togglebutton -> checkbutton; explicit button control binding; window 1234711 opens with honeycomb board and controls in x64 Titan client; release gheitmann/MyHexxagon v0.4.1.0 (MPE1 352,618 B + SHA256) passes preflight and client smoke'),
    'ListeningTo': ('run', 'S', '0.5.0.0: SVN source completed; builds x64 AnyCPU; Skype integration late-bound (no interop DLL); ListeningTo.Core packaged for plugin and repeater; release gheitmann/ListeningTo v0.5.0.0 (MPE1 65,821 B + SHA256) passes preflight and client smoke (x64 + x86)'),
    'Message Plugin': ('run', 'S', '1.0.5.0: SVN MessagePlugin; rebuilt AnyCPU for 1.39 (x64+x86, 0 errors); CompatibleVersion 1.39.0.0; removed unused MediaPortal.Hardware using; clean MPE1 6,797 B (2 files: process DLL + MCE InputDeviceMappings XML); preflight PASS; x64+x86 client smoke PASS (process starts, default mappings); release gheitmann/MessagePlugin v1.0.5.0; external WM_APP dispatch not exercised'),
    'MicasaVerde Vera Controller': ('run', 'S', '1.1.0.0: SVN VeraControl; 49 missing skin/media assets recovered; clean MPE1 with Titan skin XMLs and Media/Vera textures (54 files, 2,628,574 B); window 1972 opens and renders Vera Control layout, section selector, Scenes panel and status area in x64 Titan client (Unable to connect without a configured Vera controller); release gheitmann/VeraControl v1.1.0.0 passes preflight and client smoke'),
    'MusicBrainzRating': ('run', 'S', '1.2.0.0: SVN MusicBrainzRating; process plugin loads and starts in x64 and x86; release gheitmann/MusicBrainzRating v1.2.0.0 (MPE1 13,701 B + SHA256) passes preflight and client smoke'),
    'Music Rating Updater': ('run', 'S', '1.0.1.0: SVN MusicRatingUpdater; process plugin loads and starts in x64 and x86; release gheitmann/MusicRatingUpdater v1.0.1.0 (MPE1 10,104 B + SHA256) passes preflight and client smoke'),
    'MyAlarm': ('run', 'S', '3.0.0.0: builds x64 AnyCPU; window/detail IDs moved 5000/5001 -> 50900/50901 (1.39 reserves 5000 for WINDOW_PICTURE_EXIF); window opens in x64 test client (GUIAlarm init); release gheitmann/MyAlarm v3.0.0.0 (MPE1 48,085 B + SHA256) passes preflight and smoke'),
    'My Emulators': ('run', 'S', '0.2.0.0: SVN source; migrated GUIFacadeControl View/ViewMode to CurrentLayout/Layout; window ID moved 5678 -> 50910 (conflict with MyTorrents); guarded missing OK dialog lookup (window 2002) that threw NullReferenceException in OnPageLoad; clean MPE1 24,400 B with Titan skin file; window 50910 opens and renders My Emulators layout (empty list) in x64 Titan client; release gheitmann/MyEmulators v0.2.0.0 passes preflight and smoke'),
    'My Emulators 2': ('M', 'M', 'github.com/brownard/MyEmulators2 cloned; .NET 3.5 multi-project source incl. CommunityServerWindowsService; larger rework, not ported/released'),
    'My MPlayer': ('run', 'S', '1.0.1.0: rebuilt ExternalOSDLibrary, MPlayer_GUIPlugin and MPlayer_ExtPlayer for 1.39; fixed ambiguous Action aliases and IPlayer.Dispose override; new Titan skin XML for window 9533 (buttons 2/3/5/6/7, facade 50); hand-built MPE1 89,606 B (10 files) because MPEMaker hangs on MPlayer_GUIPlugin.dll; window 9533 opens and renders share category list in x64 Titan client; release gheitmann/MyMPlayer v1.0.1.0 passes preflight and smoke; playback/MPlayer exe not tested'),
    'MyPipes': ('run', 'S', '0.1.0.2: SVN MyPipes; 83 missing skin/texture/sound assets recovered; clean MPE1 with Titan skin assets (44 files); window 426144 opens and renders 3x2 pipe board, tiles, cursor and status panel in x64 Titan client; release gheitmann/MyPipes v0.1.0.2 (MPE1 732,457 B + SHA256) passes preflight and client smoke'),
    'MySports': ('S', 'S', 'No source: github.com/edalex86/MySports contains only README (no commits with code). Original 1.0.0.0 binary tested on 1.39 x64: preflight/smoke PASS, plugin loads/starts and creates DB tables, but all_sports.php returns HTTP 400 (TheSportsDB v1 URL rejected) and the old DefaultWideHD skin leaves no content under Titan; not released'),
    'MyVolume': ('S', 'S', 'No source: github.com/jgm509/MyVolume returns 404 (deleted/private); SVN has only 1.0.5/1.0.6 MPE1. Original 1.0.6 binary tested on 1.39 x64: preflight/smoke PASS, MyVolume.dll loads and process starts, but loadConfig reports StringToNumber format error on the old/empty config (needs setup Save and Close); not released'),
    'One Button Music': ('run', 'S', '2.0.2.0: SVN OneButtonMusic; process plugin loads and starts in x64 and x86; release gheitmann/OneButtonMusic v2.0.2.0 (MPE1 20,818 B + SHA256) passes preflight and client smoke'),
    "ShortCut'er": ('run', 'S', '2.1.3.0: SVN ShortCuter&SkinEditor; OutputType WinExe->Library, CompatibleVersion 1.39.0.0; 43 icons recovered from SVN; clean MPE1 726,245 B with Titan dialog skin and icons (45 files; built in &-free temp path because MPEMaker hangs on & in path); process plugin starts in x64 test client; release gheitmann/ShortCuter v2.1.3.0 passes preflight and client smoke'),
    'W7 Caller ID': ('run', 'S', '1.3.0.0: SVN CallerId; builds x64 AnyCPU; Outlook lookup late-bound (no Office PIA); CallerIdPlugin and ISDN Caller-ID start in x64 and x86 (ISDN reports no CAPI card); release gheitmann/CallerId v1.3.0.0 (MPE1 86,378 B + SHA256) passes preflight and client smoke (x64 + x86)'),
    'WiFiManager': ('run', 'S', '1.1.0.0: SVN WiFiManager; new Titan skin XML (title, Scan, Refresh List, facade controls), missing hover/Secure/WiFi PNGs recovered; clean MPE1 61,741 B (5 files); window 4855 opens and renders in x64 Titan client; WLAN enumeration requires WLAN API access (non-elevated test got access denied, no networks listed); release gheitmann/WiFiManager v1.1.0.0 passes preflight and smoke'),
    'YAC Listener Caller-ID': ('run', 'S', '1.3.0.0: SVN CallerId; builds x64 AnyCPU; Outlook lookup late-bound (no Office PIA); CallerIdPlugin and ISDN Caller-ID start in x64 and x86 (ISDN reports no CAPI card); release gheitmann/CallerId v1.3.0.0 (MPE1 86,378 B + SHA256) passes preflight and client smoke (x64 + x86)'),
    'Yahtzee': ('run', 'S', '0.3.0.2: SVN Yahtzee; fixed LocalizeStrings duplicate culture-key crash; recovered missing skin/dice/sound assets; duplicate skin ids and togglebutton->checkbutton fixed; clean MPE1 with Titan skin assets; window 22031923 opens with dice, scorecard and controls in x64 Titan client; release gheitmann/Yahtzee v0.3.0.2 (MPE1 2,976,616 B + SHA256) passes preflight and client smoke'),
    'Shoutcast Directory': ('blocked-service', 'L', 'yp.shoutcast.com directory API returns HTTP 404 (retired); SVN source only; not ported'),
    'OnDemand': ('blocked-service', 'L', 'requires Silverlight; UK catch-up DRM; SVN source'),
    'Online photos&friends': ('blocked-service', 'L', 'Hi5/PicasaWeb/Facebook/Flickr endpoints retired; SVN source'),
    'aMPdroid': ('none', '0', 'external Android client (WifiRemote/GMA); not an MP plugin'),
    'Axis Cameras': ('run', 'S', '1.1.3.0: Google Code archive; builds x64 after removing net40 polyfill, duplicate Common.Utils ref, x86 PlatformTarget and updating MP refs; guarded missing OK dialog lookup (window 2002) that threw NullReferenceException in OnPageLoad; clean MPE1 200,780 B with 7 plugin assemblies, Autofac, System.Windows.Interactivity and Titan skin; window 9548 opens and renders Titan layout with empty camera list (Cameras: 0) in x64 Titan client; release gheitmann/AxisCameras v1.1.3.0 passes preflight and client smoke'),
    'Download central': ('run', 'M', '1.0.5.999: dlCentral rebuilt x64 AnyCPU (0 errors) against 1.39 (Cornerstone 1.9, MovingPictures 1.9.7, MP-TVSeries 4.5, Newtonsoft.Json 13, NLog, MediaInfo.Wrapper); removed duplicate CookComputing.XmlRpcV2 ref, fixed GUIControl dialog loop and MediaInfo types; fixed handlers[-1] KeyNotFound, direct-launch fallback and null CommPath cleanup; included previously omitted MovieHandler.cs (Movies fallback handler) and initialized its MediaDetail; recovered missing skin PNGs from archived dlcentral1.05.101.zip; Titan skin added; clean MPE1 2,250,152 B (22 files) preflight and x64 smoke PASS; configured dlCentral.xml with Local Torrent Test site and comm dir: x64 Titan window renders Download search header, 1 Site(s), selected Local Torrent Test row and Torrent Search without errors; release gheitmann/DownloadCentral v1.0.5.999; live provider/FTP download flow not tested'),
    'Flash Games': ('blocked-service', 'L', 'Adobe Flash and Unity Web Player discontinued'),
    'HeadWeb': ('blocked-service', 'L', 'HeadWeb rental store closed; source pilehave/headweb-mp'),
    'Hebrew Subtitle Downloader': ('run', 'S', '2.7.1.999: Google Code archive; rebuilt HebrewSubtitleDownloader, Sratim, SubsCenterOrg and SratimUtils for 1.39 (x64+x86, 0 errors); CompatibleVersion 1.39.0.0; clean MPE1 366,174 B (6 files) with SubtitleDownloader.dll 3.0.14.0 dependency; preflight PASS; x64+x86 client smoke PASS; provider types load against SubtitleDownloader 3.0.14.0; release gheitmann/HebrewSubtitleDownloader v2.7.1.999; live provider downloads not tested'),
    'iPiMP': ('none', '0', 'external ASP.NET web interface (IIS); not an MP1 plugin'),
    'MPCoreChanger': ('none', '0', 'obsolete: Core.dll changes included since MP 1.6'),
    'mp-transmission': ('run', 'S', '1.0.0.0: AnyCPU build; clean MPE1 with Titan skin XMLs and Jayrock/Jayrock.Json dependencies (149,748 B); window 56345 opens and renders Current Torrents/Torrent Stats in x64 Titan client (no daemon configured); release gheitmann/mp-transmission v1.0.0.0 passes preflight and client smoke; old skin shows literal #header.label'),
    'MusicInfoHandler': ('run', 'S', '2.0.0.4: Google Code archive; process + GUI projects build for 1.39 (added Common.GUIPlugins reference, replaced removed Allmusic scraper HTML methods with GetAlbumUrl/WebClient, GUI CompatibleVersion 1.39.0.0); clean MPE1 18,394 B (3 files: process DLL, GUI DLL, Titan skin); window 1599 opens and renders Missing Artists / Missing Album Artists / Missing Albums in x64 Titan client; release gheitmann/MusicInfoHandler v2.0.0.4 passes preflight and smoke'),
    'MyScoreCenter': ('blocked-service', 'L', 'online settings URL sites.google.com/site/myscorecenter/MyScoreCenter2.Settings2.xml returns HTML (retired) and official package settings contain no score definitions; source built x64 (2.12.0.999, MPE1 601,604 B, preflight/smoke PASS) but window has no scores; not released'),
    'MyTorrents': ('run', 'S', '1.1.0.0 DLL / 1.3.81.0 package: builds x64 AnyCPU; window 5678 opens and renders (not connected) in x64; release gheitmann/MyTorrents v1.3.81.0 (MPE1 1,723,773 B + SHA256) passes preflight and client smoke; configured torrent backend open'),
    'my TvNiveauChecker': ('run', 'S', '0.8.4.5: Google Code archive; VB process plugin starts in x64 and x86; clean package manifest built (plugin, language, Titan/DefaultWide/Default skin assets); release gheitmann/myTvNiveauChecker v0.8.4.5 (MPE1 102,057 B + SHA256) passes preflight and client smoke'),
    'NotificationBar': ('run', 'S', '0.8.3.0: Google Code archive; rebuilt AnyCPU for 1.39 (x64+x86, 0 errors); CompatibleVersion 1.39.0.0; clean MPE1 19,396 B (4 files) with Titan NotificationBar.xml and Notification/Warning PNG; preflight PASS; x64+x86 client smoke PASS; overlay verified on x64 Titan BasicHome (information icon + text); release gheitmann/NotificationBar v0.8.3.0'),
    'Pandora MusicBox': ('blocked-service', 'L', 'Pandora unofficial API/geo restrictions; Google Code source'),
    'PureAudio Music Player': ('M', 'M', 'source github.com/Symphy/pureaudio-mediaportal-plugin (.NET 4.5 external WASAPI player, x86 + C++/CLI ASIO.Interop/WMPEffects.Interop v141); not ported/released'),
    'Translator': ('run', 'M', '1.0.0.999: mp-translator source rebuilt AnyCPU against 1.39 (0 errors); CompatibleVersion 1.39.0.0; assembly/file 1.0.0.999; obsolete output/post-build paths fixed, sgen disabled; DefaultWide + added Titan skins; clean MPE1 140,041 B (7 files); preflight PASS; x64 smoke PASS; Titan window renders Translator UI (DictCC, Englisch to Deutsch) without errors; release gheitmann/Translator v1.0.0.999; external translation request/virtual keyboard not tested'),
    'MediaPortal Url Source Splitter': ('run', 'M', 'included in MediaPortal 1.39 TV Server installation as MPIPTVSource.ax and MPIPTV_FILE/HTTP/RTP/RTSP/UDP.dll; merged branch, no separate port package required'),
    'Youtube.Fm': ('blocked-service', 'L', 'Source mirror andrewjswan/youtube-fm-for-mediaportal (447 files, 2015); YouTube Data API v2 retired; current API needs a new plugin (L).'),
    'AirPlayer': ('M', 'M', 'source github.com/brownard/ShairportSharp exists (last push 2015; C# AirPlay server + MP plugin); not ported/released'),
    'BackupSettings': ('run', 'S', '1.3.0.999: rebuilt all four projects (MP plugin, MP exe, TV plugin, RestartSetupTV) for 1.39; CompatibleVersion 1.39.0.0; clean MPE1 1,134,278 B with MP/TV payloads and PDF docs; TV plugin loads in x64 probe (13 types, 0 errors); MP process plugin starts in x64 client; release gheitmann/BackupSettings v1.3.0.999 passes preflight and smoke'),
    'DVDArt Plugin': ('run', 'S', '1.0.5.999: Mediaportal-Plugin-Team/DVDArt rebuilt x64/x86 0 errors for 1.39; MyFilms compile-time reference removed and AntMovieCatalog.xsd embedded for direct catalog parsing; tagnetlib 1.0.0.0 bundled; clean MPE1 9,790,998 B (9 files, launcher x86/x64, SQLite.Interop x86/x64); preflight PASS against clean 1.39 target; x64 and x86 client smoke PASS; release gheitmann/DVDArt v1.0.5.999; live fanart.tv/themoviedb scraping and config dialogs not tested'),
    'MPSync': ('run', 'S', '1.0.5.999: VB.NET process plugin rebuilt for 1.39; clean MPE1 2,128,726 B with MPSync.dll, System.Data.SQLite, MPSync_DirectoryEnumerator, x86/x64 SQLite.Interop and x64 launcher (6 files); process starts in x64 test client; release gheitmann/MPSync v1.0.5.999 passes preflight and client smoke; forum reports x86/x64'),
    'Spectrum Analyzer': ('run', 'S', '2.0.0.999: AnyCPU build; process plugin loads and starts in x64 and x86; release gheitmann/SpectrumAnalyzer v2.0.0.999 (MPE1 + SHA256) passes preflight and client smoke'),
    'MyVideo Importer': ('run', 'S', '1.0.1.999 DLL / 1.2.0.0 package: AnyCPU build; window 99555 opens and renders in x64 (Titan skin); release gheitmann/MyVideoImporter v1.2.0.0 (MPE1 809,145 B + SHA256) passes preflight and window-plugin smoke'),
    'Netflix Wrapper': ('blocked-service', 'L', 'Netflix HTML/DRM path gone; sytone/MediaPortalNetflixWrapper'),
        'WatchedSynchronizer': ('run', 'S', '0.5.4.4: builds AnyCPU after Configuration.exe/MP-TVSeries reference fixes; null-config startup fix; process loads and starts in x64 and x86; release gheitmann/WatchedSynchronizer v0.5.4.4 (MPE1 + SHA256) passes preflight and client smoke; sync target database open'),
    'MediaPortal IPTV filter and url source splitter': ('run', 'M', 'included in MediaPortal 1.39 TV Server installation as MPIPTVSource.ax and MPIPTV_FILE/HTTP/RTP/RTSP/UDP.dll; merged branch, no separate port package required'),
    'EasyMote': ('none', '0', 'external Android remote app; easymote.com gone; not an MP plugin'),
    'HECo - Home Entertainment Control': ('none', '0', 'external client app (hecp-app.com); not an MP plugin'),
    'MPTvScheduler for Android': ('none', '0', 'external Android client app (MPExtended); not an MP plugin'),
    'TvPortal for AppleTV': ('none', '0', 'external tvOS client app (MPExtended); not an MP plugin'),
    'TvPortal for iOS': ('none', '0', 'external iOS client app (MPExtended); not an MP plugin'),
    'xpTunes': ('none', '0', 'Windows Sidebar gadget; not an MP plugin'),
    'BBC Weather': ('blocked-service', 'L', 'BBC weather data feeds retired; no source'),
    'Google Calendars': ('blocked-service', 'L', 'Google Calendar GData API retired; no source'),
    'Mein Kinoprgramm': ('blocked-service', 'L', 'listing states non-functional; cinema data source gone'),
    'My Netflix': ('blocked-service', 'L', 'Netflix instant-view API/DRM retired; no source'),
    'NetflixAlpha': ('blocked-service', 'L', 'Netflix API closed; project site gone'),
    'MyPlexMedia': ('blocked-service', 'L', 'legacy Plex plugin API retired; no source'),
    'museMote Server for iPad': ('blocked-service', 'L', 'iPad remote app discontinued; vendor site gone; no source'),
    'Opera Mobile Launcher (Web Browser)': ('blocked-service', 'L', 'Opera Mobile Emulator discontinued; no source'),
    'Videoload Plugin (German only)': ('blocked-service', 'L', 'Videoload store closed; no source'),
    'yrWeather': ('blocked-service', 'L', 'legacy yr.no place feed retired; no source'),
    'My Anime 2': ('blocked-service', 'L', 'superseded by My Anime 3 (blocked: Shoko/TVDB v1); no source'),
    'TV Server Thumbnailer Script': ('blocked-service', 'L', 'TheTVDB v1 retired; script only; no source'),
    'Stocks & Indices (deprecated)': ('blocked-service', 'L', 'deprecated; finance data feeds retired; no source'),
    'MP3D': ('blocked-nosource', 'L', 'Codeplex project gone; source not published elsewhere'),
    'EmailScheduler': ('blocked-nosource', 'L', 'development stopped; no public source found'),
    'EndlessCheez': ('blocked-nosource', 'L', 'MP 1.2 beta game; no source'),
    'MyChitChat': ('blocked-nosource', 'L', 'MP 1.2 beta plugin; no source'),
    'GuiControlsDemo': ('blocked-nosource', 'L', 'demo plugin for controls; no source'),
    'MuSh-Stopper': ('blocked-nosource', 'L', 'marked no longer available; no source'),
    'Asterisk Caller ID Lookup': ('blocked-nosource', 'L', 'Asterisk AMI listener; no source'),
    'ARC - Audio Renderer Changer': ('blocked-nosource', 'L', 'Windows audio endpoint switching; no source'),
    'Bluray Handler 0.9.7': ('blocked-nosource', 'L', 'player-factory wrapper; no source'),
    'DirecTV SHEF IP Control': ('blocked-nosource', 'L', 'DirecTV SHEF IP control; no source'),
    'EventGhostPlus': ('blocked-nosource', 'L', 'EventGhost integration; no public source found'),
    'eventTrigger': ('blocked-nosource', 'L', 'htpcsolutions.com gone; no source'),
    'File Explorer': ('run', 'M', '1.7.0.999: SVN source rebuilt against 1.39 x64 (0 errors); CompatibleVersion 1.39.0.0; assembly/file version 1.7.0.999; clean MPE1 1,299,194 B with Titan/default skin, language and config files plus platform-conditioned x86/x64 Compression.dll; preflight PASS; x64 client smoke PASS; x64 Titan window renders dual-pane Files view with C:\\ listings, menu buttons and page counters (1/4); release gheitmann/FileExplorer v1.7.0.999; exhaustive file operations and x86 runtime not tested'),
    'HNBTecaj': ('blocked-nosource', 'L', 'Croatian National Bank rates; no source'),
    'iSpy': ('blocked-nosource', 'L', 'legacy iSpy endpoint; no source'),
    'meteo.hr': ('blocked-nosource', 'L', 'meteo.hr scrape; no source'),
    'MPDomoticz': ('blocked-nosource', 'L', 'Domoticz API; no source'),
    'MP ONLINE MIXES': ('blocked-nosource', 'L', 'SoundCloud mix search; no source'),
    'MP Photo Slideshow': ('blocked-nosource', 'L', 'template slideshow plugin; no source'),
    'MPSeries mover': ('blocked-nosource', 'L', 'series file mover utility; no source'),
    'MPStreamRipper': ('blocked-nosource', 'L', 'external streamripper frontend; no source'),
    'MP Upnp Renderer': ('blocked-nosource', 'L', 'UPnP renderer plugin; no source'),
    'MyWebradio': ('blocked-nosource', 'L', 'bundled station list plugin; no source'),
    'Recordings Copier and Deleter': ('blocked-nosource', 'L', 'TV Server copy/delete automation; no source'),
    'Satellite Manager': ('blocked-nosource', 'L', 'satellite tuning web scrape; no source'),
    'Smart Playlists': ('blocked-nosource', 'L', 'smart playlist plugin; no source'),
    'Streamradio': ('blocked-nosource', 'L', 'BASS streaming radio plugin; no source'),
    'TEMPer': ('blocked-nosource', 'L', 'USB TEMPer sensor plugin; no source'),
    'RAW Picture Viewer': ('blocked-nosource', 'L', 'RAW codec viewer; no source'),
    'Web Radio Importer': ('blocked-nosource', 'L', 'TV Server stream import plugin; no source'),
    'WOL-PowerManager': ('blocked-nosource', 'L', 'Wake-on-LAN automation; no source'),
    'Essential': ('blocked-nosource', 'L', 'skin for discontinued MPDisplay++ host; mpdisplay2.de dead'),
    'Essential Widescreen': ('blocked-nosource', 'L', 'skin for discontinued MPDisplay++ host; mpdisplay2.de dead'),
    'MPDisplay++ - Avallanche Skin (WideScreen)': ('blocked-nosource', 'L', 'skin for discontinued MPDisplay++ host; mpdisplay2.de dead'),
    'MPDisplay++ - Avallanche Skin': ('blocked-nosource', 'L', 'skin for discontinued MPDisplay++ host; mpdisplay2.de dead'),
    'MPDisplay++ - Avalon Skin (Widescreen)': ('blocked-nosource', 'L', 'skin for discontinued MPDisplay++ host; mpdisplay2.de dead'),
    'MPDisplay++ - Avalon Skin': ('blocked-nosource', 'L', 'skin for discontinued MPDisplay++ host; mpdisplay2.de dead'),
    'MPDisplay++ - Extended Display/Touchscreen Plugin': ('blocked-nosource', 'L', 'MPDisplay++ host discontinued; mpdisplay2.de dead; no source'),
    'MPDisplay++ - Streamed Skin (Widescreen)': ('blocked-nosource', 'L', 'skin for discontinued MPDisplay++ host; mpdisplay2.de dead'),
    'MPDisplay++ - StreamedMP Skin': ('blocked-nosource', 'L', 'skin for discontinued MPDisplay++ host; mpdisplay2.de dead'),

}

# Repository listing names that differ from the assessed status key.
ALIASES = {
    "Bing Image": "Bing Images",
    "ShowTimes": "ShowTimes Plugin Suite V3",
    "Schedules Direct": "SchedulesDirect Guide Importer",
    "Global Music Search": "Global Search",
    "MPTagThat": "MPTagThat 2",
    "Intelligent Frame Correction": "Intelligent Frame Correction (IFC)",
    "BrowseTheWeb": "Browse The Web / Webbrowser",
    "AtmoLight": "AtmoLight plugin for AtmoWin / Hyperion / AtmoHue",
    "World Weather (original)": "World Weather",
}
REPO_ALIAS = {v: k for k, v in ALIASES.items()}
REPO_ALIAS["MPTagThat2"] = "MPTagThat"


for _n, _note in BLOCKED_NOTES.items():
    if _n in STATUS:
        _c, _e, _ = STATUS[_n]
        STATUS[_n] = (_c, _e, _note)


SKIN_STATUS = {
    "StreamedMP": "1.39 (c) 3.2.3",
    "Avalon Skin": "1.39 (c) 1.5.3.0",
    "Avallanche": "1.39 (c) 1.6.1.0",
    "Mustayaluca": "1.39 (c) 0.6.3.0",
    "Xtreme": "1.39 (c) 1.9.1",
    "LCARS": "1.39 official (11.5 release tested; Basic Home renders; no fork)",
    "Titan Extended": "1.39 (c) 5.0.1.7",
    "TITANIUS": "1.39 (c) 1.8.0.x",
    "aMPed": "1.39 (c) 4.1.0 (1080p)",
    "MayaHD": "1.39 (c) 1.8.0.0",
    "Apollo": "1.39 (c) 1.2.0",
    "DefaultWide HD": "core (ships with 1.39)",
    "Ares": "1.39 (c) 1.4.0.999",
    "PureVisionHD 1080": "1.39 partial (official 12.6: frame renders, Basic Home empty)",
    "PureVisionHD Xmas Edition": "1.39 partial (official 12.6: frame renders, Basic Home empty)",
}

SKIN_REPO = {
    "TITANIUS": "https://github.com/gheitmann/Titanius",
    "aMPed": "https://github.com/gheitmann/aMPed",
    "MayaHD": "https://github.com/gheitmann/MayaHD",
    "Avalon Skin": "https://github.com/gheitmann/Avalon",
    "Avallanche": "https://github.com/gheitmann/Avallanche",
    "Mustayaluca": "https://github.com/gheitmann/Mustayaluca",
    "Apollo": "https://github.com/gheitmann/Apollo",
    "DefaultWide HD": "https://github.com/Mediaportal-Plugin-Team/DefaultWideHD",
    "Ares": "https://github.com/gheitmann/Ares",
}

SOURCE_OVERRIDE = {
    "OnlineVideos": "https://github.com/MediaPortal/mp-onlinevideos2",
    "Extensions": "https://github.com/Mediaportal-Plugin-Team/mpei-plugin",
    "MultiShortcut": "https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MultiShortcut/",
    "MyPrograms": "https://github.com/gheitmann/MyPrograms",
    "RadioTime": "https://github.com/gheitmann/RadioTime",
    "Burner": "https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Burner/",
    "MovPicNFO": "https://github.com/Scrounger/movpicnfo",
    "Intelligent Frame Correction": "https://github.com/Marvman/intelligent-frame-correction",
    "mpNZB": "https://github.com/Shukuyen/mpNZB",
    "TVWishList": "https://github.com/huha001/TvWishList",
    "TsBufferExtractor": "https://github.com/regeszter/TsBufferExtractor",
    "MPCleaner": "https://github.com/m3rcury/MPCleaner",
    "My Films": "https://github.com/GuzziMP/my-films",
    "mvCentral": "https://github.com/andrewjswan/mvcentral",
    "CECRemote": "https://github.com/andrewjswan/CECRemote",
    "AtmoLight": "https://github.com/gheitmann/AtmoLight",
    "My Anime 3": "https://github.com/ShokoAnime/MyAnime3",
    "MyVideoRedo": "https://github.com/bpohvoodoo/MPVideoRedo5",
    "Clickfinder ProgramGuide": "https://github.com/gheitmann/ClickfinderProgramGuide",
    "BrowseTheWeb": "https://github.com/Mediaportal-Plugin-Team/BrowseTheWeb",
    "PowerScheduler++": "https://github.com/MediaPortal/MediaPortal-1",
    "MPTagThat": "https://github.com/MediaPortal/MPTagThat-2",
    "ComSkip Monitored": "https://github.com/erikkaashoek/Comskip",
    "World Weather": "https://github.com/gheitmann/WorldWeather",
    "World Weather Lite": "",
    "World Weather Lite (SharpDX)": "",
    "World Weather (original)": "",
}
# source links verified for the 15 Dec 2026 assessment batch (15 Dec 2026)
TRIAGE_SOURCE_OVERRIDE = {
    'AirPlayer': 'https://github.com/brownard/ShairportSharp',
    'Android Remote': 'https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/AndroidRemote/',
    'Axis Cameras': 'https://code.google.com/archive/p/axis-camera-mpplugin/',
    'BackupSettings': 'https://github.com/Mediaportal-Plugin-Team/BackupSettings',
    'Canadian Weather Using Environment Canada Content': 'https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/CanadianWeather/',
    'CentralizedDatabase': 'https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/CentralizedDatabase/',
    'Connect 4': 'https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Connect4/',
    'DVDArt Plugin': 'https://github.com/gheitmann/DVDArt',
    'Download central': 'https://code.google.com/archive/p/dlcentral/',
    'File Explorer': 'https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/File%20Explorer/',
    'FRITZ!Box Manager': 'https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/FritzBox/',
    'Flash Games': 'https://code.google.com/archive/p/mp-flashgames/',
    'Frustration': 'https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Frustration/',
    'HeadWeb': 'https://github.com/pilehave/headweb-mp',
    'Hebrew Subtitle Downloader': 'https://code.google.com/archive/p/hebrewsubtitledownloader/',
    'Hexxagon': 'https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyHexxagon/',
    'ListeningTo': 'https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/ListeningTo/',
    'MPCoreChanger': 'https://github.com/ambilight-4-mediaportal/MPCoreChanger',
    'MPSync': 'https://github.com/Mediaportal-Plugin-Team/MPSync',
    'MediaPortal IPTV filter and url source splitter': 'https://github.com/MediaPortal/MediaPortal-1/tree/MP1-4155-FEAT-Merge_of_IPTV_filter_and_MediaPortal_Url_Source_Splitter',
    'MediaPortal Url Source Splitter': 'https://github.com/MediaPortal/MediaPortal-1/tree/MP1-4155-FEAT-Merge_of_IPTV_filter_and_MediaPortal_Url_Source_Splitter',
    'Message Plugin': 'https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MessagePlugin/',
    'MicasaVerde Vera Controller': 'https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/VeraControl/',
    'Music Rating Updater': 'https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MusicRatingUpdater/',
    'MusicBrainzRating': 'https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MusicBrainzRating/',
    'MusicInfoHandler': 'https://code.google.com/archive/p/musicinfohandler/',
    'My Emulators': 'https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyEmulators/',
    'My Emulators 2': 'https://github.com/brownard/MyEmulators2',
    'My MPlayer': 'https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyMPlayer/',
    'MyAlarm': 'https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyAlarm/',
    'MyPipes': 'https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyPipes/',
    'MyScoreCenter': 'https://code.google.com/archive/p/scorecenter/',
    'MySports': 'https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Sport/',
    'MyTorrents': 'https://github.com/Mediaportal-Plugin-Team/mp-mytorrents',
    'MyVideo Importer': 'https://github.com/andrewjswan/mediaportal-myvideo-importer',
    'MyVolume': 'https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyVolume/',
    'Netflix Wrapper': 'https://github.com/sytone/MediaPortalNetflixWrapper',
    'NotificationBar': 'https://code.google.com/archive/p/mpnotificationbar/',
    'OnDemand': 'https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/OnDemand/',
    'One Button Music': 'https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/OneButtonMusic/',
    'Online photos&friends': 'https://code.google.com/archive/p/social-plugin/',
    'Pandora MusicBox': 'https://code.google.com/archive/p/pandora-musicbox/',
    'PureAudio Music Player': 'https://code.google.com/archive/p/pureaudio-mediaportal-plugin/',
    "ShortCut'er": 'https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/ShortCuter&amp;SkinEditor/',
    'Shoutcast Directory': 'https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/ShoutcastDirectory/',
    'Spectrum Analyzer': 'https://github.com/andrewjswan/mediaportal.spectrum.analyzer',
    'Translator': 'https://code.google.com/archive/p/mp-translator/',
    'W7 Caller ID': 'https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/CallerId/',
    'WatchedSynchronizer': 'https://github.com/antihero05/WatchedSynchronizer',
    'WiFiManager': 'https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/WiFiManager/',
    'YAC Listener Caller-ID': 'https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/CallerId/',
    'Yahtzee': 'https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Yahtzee/',
    'Youtube.Fm': 'https://github.com/andrewjswan/youtube-fm-for-mediaportal',
    'aMPdroid': 'https://code.google.com/archive/p/a-mp-droid/',
    'iPiMP': 'https://code.google.com/archive/p/ipimp/',
    'mp-transmission': 'https://github.com/bushbrother/mp-transmission',
    'my TvNiveauChecker': 'https://code.google.com/archive/p/mytvniveauchecker/',
}
for _k, _v in TRIAGE_SOURCE_OVERRIDE.items():
    SOURCE_OVERRIDE.setdefault(_k, _v)



def repo_for(name):
    n = norm(name)
    best = None
    for rname, full, pushed, arch in REPOS:
        rn = norm(rname)
        if not rn or not n:
            continue
        if rn == n or rn.startswith(n) or n.startswith(rn):
            if best is None or pushed > best[2]:
                best = (rname, full, pushed, arch)
    return best


def source_for(name):
    if name in SOURCE_OVERRIDE:
        return SOURCE_OVERRIDE[name]
    rep = repo_for(name)
    return ("https://github.com/" + rep[1]) if rep else ""


def link(url, text=None):
    if not url:
        return "-"
    return "[%s](%s)" % (text or url.replace("https://", ""), url)


NOTE_REPLACEMENTS = [
    ('Mediaportal-Plugin-Team/BackupSettings AnyCPU (v1.3.0.29, 2025)', 'Upstream AnyCPU v1.3.0.29 (2025); build/package/test open'),
    ('Mediaportal-Plugin-Team/DVDArt AnyCPU (v1.0.5.108, 2024)', 'Upstream AnyCPU v1.0.5.108 (2024); build/package/test open'),
    ('Mediaportal-Plugin-Team/MPSync AnyCPU (v1.0.5.124, 2024)', 'Upstream AnyCPU v1.0.5.124 (2024); build/package/test open'),
    ('Mediaportal-Plugin-Team/mp-mytorrents updated for 1.39 x64', 'Upstream repo updated for 1.39 x64; build/package/test open'),
    ('andrewjswan/mediaportal.spectrum.analyzer AnyCPU (v2.0.0.22)', 'Upstream AnyCPU v2.0.0.22 (2024); build/package/test open'),
    ('andrewjswan/mediaportal-myvideo-importer AnyCPU (v1.0.1.19)', 'Upstream AnyCPU v1.0.1.19 (2024); build/package/test open'),
    ('github.com/bushbrother/mp-transmission; Transmission RPC', 'GitHub source; Transmission RPC; retarget + MPE1 open'),
    ('github.com/antihero05/WatchedSynchronizer; deprecated upstream', 'GitHub source; deprecated upstream; retarget + MPE1 open'),
    ('SVN AndroidRemote; web-server remote; retarget + MPE1', 'SVN source; web-server remote; retarget + MPE1 open'),
    ('SVN Connect4; simple game; retarget + MPE1', 'SVN source; simple board game; retarget + MPE1 open'),
    ('SVN FritzBox; FRITZ!Box call/info integration', 'SVN source; FRITZ!Box call/info integration; retarget + MPE1 open'),
    ('SVN Frustration; simple game; retarget + MPE1', 'SVN source; simple board game; retarget + MPE1 open'),
    ('SVN MyHexxagon; simple game; retarget + MPE1', 'SVN source; simple board game; retarget + MPE1 open'),
    ('SVN ListeningTo; listening-status integration', 'SVN source; listening-status integration; retarget + MPE1 open'),
    ('SVN MessagePlugin; old messaging plugin', 'SVN source; old messaging plugin; retarget + MPE1 open'),
    ('SVN VeraControl; Vera HTTP scene control', 'SVN source; Vera HTTP scene control; retarget + MPE1 open'),
    ('SVN MusicBrainzRating; rating submit', 'SVN source; MusicBrainz rating submit; retarget + MPE1 open'),
    ('SVN MusicRatingUpdater; writes ratings to tags', 'SVN source; writes ratings to file tags; retarget + MPE1 open'),
    ('SVN MyAlarm; local alarm/reminder', 'SVN source; local alarm/reminder; retarget + MPE1 open'),
    ('SVN MyEmulators; external emulator launcher', 'SVN source; external emulator launcher; retarget + MPE1 open'),
    ('SVN MyEmulators + github.com/brownard/MyEmulators2; rework', 'SVN + GitHub source; larger rework; retarget + MPE1 open'),
    ('SVN MyMPlayer; external MPlayer window', 'SVN source; external MPlayer window; retarget + MPE1 open'),
    ('SVN MyPipes; puzzle game; retarget + MPE1', 'SVN source; puzzle game; retarget + MPE1 open'),
    ('SVN Sport; TheSportsDB.com API', 'SVN source; TheSportsDB.com API; retarget + MPE1 open'),
    ('SVN MyVolume; per-channel volume values', 'SVN source; per-channel volume values; retarget + MPE1 open'),
    ('SVN OneButtonMusic; play-key handling', 'SVN source; play-key handling; retarget + MPE1 open'),
    ('SVN ShortCuter&SkinEditor; keyboard shortcuts', 'SVN source; keyboard shortcuts + skin editor; retarget + MPE1 open'),
    ('SVN CallerId; W7 Caller ID client', 'SVN source; W7 Caller ID client; retarget + MPE1 open'),
    ('SVN WiFiManager; WLAN connect UI', 'SVN source; WLAN connect UI; retarget + MPE1 open'),
    ('SVN CallerId; YAC caller ID client', 'SVN source; YAC caller ID client; retarget + MPE1 open'),
    ('SVN Yahtzee; dice game; retarget + MPE1', 'SVN source; dice game; retarget + MPE1 open'),
    ('SVN ShoutcastDirectory; directory API to update', 'SVN source; SHOUTcast directory API to update; retarget + MPE1 open'),
    ('SVN CanadianWeather; Environment Canada feed URLs to check', 'SVN source; Environment Canada feed URLs to check; retarget + MPE1 open'),
    ('SVN CentralizedDatabase; multi-HTPC DB/folder sync', 'SVN source; multi-HTPC database/folder sync; retarget + MPE1 open'),
    ('github.com/brownard/ShairportSharp; AirPlay server + MP plugin', 'GitHub source; AirPlay server + MP plugin; retarget + MPE1 open'),
    ('Google Code source archive; SubtitleDownloader provider', 'Google Code archive; Subtitle Downloader provider; retarget + test open'),
]

REPO_DATES = {}


def iso_date(value):
    if not value:
        return "-"
    value = html.unescape(str(value)).strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        return value
    for fmt in ("%d %B %Y", "%d. %B %Y", "%B %d, %Y"):
        try:
            return datetime.strptime(value, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    m = re.search(r"\d{4}-\d{2}-\d{2}", value)
    return m.group(0) if m else "-"


def repo_last_change(url):
    m = re.match(r"https://github\.com/([^/]+/[^/#?]+)", url or "")
    if not m:
        return "-"
    slug = m.group(1).rstrip("/").removesuffix(".git")
    info = REPO_DATES.get(slug)
    if not info:
        return "-"
    rel = info.get("latest_release") or {}
    return iso_date(rel.get("date") or info.get("pushed_at"))


def hover_link(url, text="yes"):
    if not url:
        return "no"
    return "[%s](%s)" % (text, url)


def version_arrow(old, new):
    old = html.unescape(old or "").strip()
    new = html.unescape(new or "").strip()
    if old and new:
        return new if old == new else "%s → %s" % (old, new)
    return new or old or "-"


def repo_release_tag(url):
    m = re.match(r"https://github\.com/([^/]+/[^/#?]+)", url or "")
    if not m:
        return ""
    slug = m.group(1).rstrip("/").removesuffix(".git")
    info = REPO_DATES.get(slug) or {}
    rel = info.get("latest_release") or {}
    return (rel.get("tag") or "").lstrip("vV")


def split_version_note(note):
    m = re.match(r"^(\d+(?:\.\d+)+[A-Za-z0-9.\-]*)(.*)$", note.strip())
    if not m:
        return "-", note
    ver, rest = m.group(1), m.group(2).strip()
    if rest.startswith("("):
        depth = 0
        for idx, ch in enumerate(rest):
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
                if depth == 0:
                    rest = rest[1:idx] + rest[idx + 1:]
                    break
    rest = rest.lstrip(",:").strip()
    return ver, rest



def release_link(repo_url):
    """Direct link to the GitHub release page when the source lives under gheitmann."""
    if repo_url and "github.com/gheitmann/" in repo_url:
        return "[Release](%s/releases/latest)" % repo_url.rstrip("/")
    return "-"

def main():
    entries = list(csv.DictReader(open(sys.argv[1], encoding="utf-8"), delimiter=";"))
    skin_extras = {r["name"]: r for r in csv.DictReader(open(sys.argv[2], encoding="utf-8"), delimiter=";")}
    dst = sys.argv[3]
    global REPO_DATES
    _rd = os.path.join(os.path.dirname(os.path.abspath(__file__)), "repo_dates.json")
    if os.path.exists(_rd):
        REPO_DATES = json.load(open(_rd, encoding="utf-8"))

    skins = [r for r in entries if r["kategorie"].startswith("Skins")]
    plugins = [r for r in entries if r["kategorie"].startswith("Plugins")]

    o = []
    o.append("# MediaPortal 1.39 — plugin & skin compatibility overview\n")
    o.append("Status: **19 December 2026**. Maintained by the MediaPortal 1.39 port work "
             "(GitHub: [gheitmann](https://github.com/gheitmann)).\n")
    o.append("**Wiki version (community-editable):** "
             "https://www.team-mediaportal.com/wiki/display/MediaPortal1/MediaPortal+1.39+%E2%80%93+Plugin+and+Skin+Compatibility\n"
             "(short link: https://www.team-mediaportal.com/wiki/x/AwBSQ)\n")

    o.append("## Quick start: what you need for 1.39\n")
    o.append("| Step | What | Where |")
    o.append("|---|---|---|")
    o.append("| 1 | MediaPortal 1.39 setup (x64 or x86) | "
             "[MediaPortal-1 release](https://github.com/MediaPortal/MediaPortal-1/releases/tag/Release_1.39.0) |")
    o.append("| 2 | Skin: Backdrop (the 1.39 port of the classic look) | "
             "[gheitmann/Backdrop releases](https://github.com/gheitmann/Backdrop/releases/latest) |")
    o.append("| 3 | Extensions browser (MyExtensions2) 1.6.0.8 | "
             "[gheitmann/MPEIPlugin releases](https://github.com/gheitmann/MPEIPlugin/releases/latest) |")
    o.append("| 4 | Any other plugin or skin from the tables below | "
             "column **Download** in the row |")
    o.append("")
    o.append("Rows marked **✅ 1.39** ship a packaged port that passed preflight and load/smoke checks in x86 and x64; "
             "this is a release-and-load status, not a proof of full functionality. "
             "Evidence stages P0-P4 are tracked in the [audit report](https://github.com/gheitmann/mp1-139-compatibility/blob/main/audit/AUDIT-REPORT.md). Everything else is marked as open or blocked.\n")
    _st_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "audit", "status.json")
    if os.path.exists(_st_path):
        _st = json.load(open(_st_path, encoding="utf-8"))
        o.append("## Audit status (19 December 2026)\n")
        o.append("Functional audit of all %d released packages on clean and full MediaPortal 1.39 clients: "
                 "**0 pending / unclassified items**. The remaining findings are documented optional-dependency, "
                 "hardware or retired external-service limits; see the [final closure](https://github.com/gheitmann/mp1-139-compatibility/blob/main/audit/CLOSURE.md) "
                 "and the [audit report](https://github.com/gheitmann/mp1-139-compatibility/blob/main/audit/AUDIT-REPORT.md).\n" % len(_st))
        o.append("| Stage | pass | fail | blocked | n/a |")
        o.append("|---|---:|---:|---:|---:|")
        for _stage in ("P0", "P1", "P2", "P3", "P4"):
            _vals = [_st[_pkg]["status"].get(_stage, "") for _pkg in _st]
            o.append("| %s | %d | %d | %d | %d |" % (_stage, _vals.count("pass"), _vals.count("fail"), _vals.count("blocked"), _vals.count("n/a")))
        o.append("")
    o.append("## Where the data comes from\n")
    o.append("Every row is based on the MediaPortal extension repository, re-read on 15 December 2026 "
             "(all 314 listings: 184 plugins, 42 skins, 88 logos/HTPC tools/MP2 entries outside this page): "
             "version, last update, author, support thread and download link come from the entry's own "
             "page. The support column falls back to the entry's forum category when no single main "
             "thread exists. The *newest in forum* column comes from the RSS feed of that category, so a "
             "skin whose repository entry is old but whose thread is active is visible as such. "
             "Repository links were matched against the GitHub organisation *Mediaportal-Plugin-Team* and "
             "the *gheitmann* account; a name hit from a plain text search is not enough, and every "
             "external source in the list was checked with an HTTP request. The 1.39 column is this "
             "project's own measurement: built against the 1.39 assemblies, started in the portable x86 "
             "and x64 clients, checked in `MediaPortal.log`. Where nothing is claimed, nothing was tested.\n")

    o.append("| Symbol | Meaning |\n|---|---|\n"
             "| **✅ 1.39** | released package: 1.39 build, preflight and load/smoke passed in x86 and x64; functional audit status separate (P0-P4) |\n"
             "| **core** | part of MediaPortal 1.39 itself |\n"
             "| **build open** | compiles against 1.39, runtime test still open (not released) |\n"
             "| **portable S / M** | source available; effort estimate up to 2 / 3-10 person-days |\n"
             "| **blocked (L)** | not portable as-is: missing source, dead service or native x86 code; notes give the missing piece |\n")

    o.append("Dates are ISO `YYYY-MM-DD`; tables are sorted by **Last change** (newest first). "
             "**Last change** is the latest dated change: the 1.39 release for ✅ 1.39 rows, otherwise the "
             "repository entry or source repository (GitHub release/commit dates re-read 2026-12-15). "
             "**Version** uses `old → new` where the 1.39 port changed the version. "
             "**Change before 1.39** is the date of the repository entry before the 1.39 version; `-` if the "
             "row has no new version or the date is unknown/identical. "
             "**Code**: `yes` links to the verified source tree (hover shows the URL), `no` means no public "
             "source was found. Notes list missing pieces, blockers and open work.\n")
    o.append("## 1. Skins — all %d entries of the repository\n" % len(skins))
    o.append("| Skin | 1.39 | Version | Last change | Change before 1.39 | Code | Download | Author / Support | Newest in forum |")
    o.append("|---|---|---|---|---|---|---|---|---|")
    skin_rows = []
    for s in skins:
        ex = skin_extras.get(s["name"], {})
        if s["thread"]:
            support = link(s["thread"], "thread")
        elif ex.get("forum_node"):
            support = link(ex["forum_node"], "forum")
        else:
            support = "-"
        author = html.unescape(s["author"] or "-")
        asup = author if support == "-" else "%s · %s" % (author, support)
        newest = "-"
        if ex.get("forum_latest_date"):
            t = ex.get("forum_latest_thread") or ""
            t = t if len(t) <= 28 else t[:25] + "..."
            newest = "%s %s" % (ex["forum_latest_date"], t)
        repo_url = SKIN_REPO.get(s["name"]) or source_for(s["name"])
        code = hover_link(repo_url, "yes") if repo_url else "no"
        st = SKIN_STATUS.get(s["name"], "not tested")
        old_ver, old_date = s["version"], iso_date(s["last_update"])
        if st.startswith("1.39 (c)"):
            compat = "✅ 1.39"
            ver = st[len("1.39 (c)"):].strip() or old_ver or "-"
            version = version_arrow(old_ver, ver)
            last = repo_last_change(repo_url) if repo_url else "-"
            before = old_date if old_date != "-" and old_date != last else "-"
        elif st.startswith("1.39 official"):
            compat, version = "1.39 official", old_ver or "-"
            last, before = old_date, "-"
        elif st.startswith("1.39 partial"):
            compat, version = "1.39 partial", old_ver or "-"
            last, before = old_date, "-"
        elif st.startswith("core"):
            compat, version = "core", old_ver or "-"
            last = repo_last_change(repo_url) if repo_url else "-"
            if last == "-":
                last = old_date
            before = "-"
        elif st.startswith("author maintains"):
            compat, version = "author maintained", old_ver or "-"
            last, before = old_date, "-"
        else:
            compat, version = "not tested", old_ver or "-"
            last, before = old_date, "-"
        skin_rows.append((last, html.unescape(s["name"]).lower(),
                          "| %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
                              html.unescape(s["name"]), compat, version or "-", last, before,
                              code, release_link(repo_url), asup, newest)))
    skin_rows.sort(key=lambda x: x[1])
    skin_rows.sort(key=lambda x: (x[0] != "-", x[0]), reverse=True)
    for row in skin_rows:
        o.append(row[2])
    o.append("")

    groups = [("run", "## 2. Plugins running on MediaPortal 1.39"),
              ("build", "## 3. Builds against 1.39, runtime test still open"),
              ("none", "## 4. No port needed"),
              ("S", "## 5. Portable with small effort (S, up to 2 person-days)"),
              ("M", "## 6. Portable with medium effort (M, 3 to 10 person-days)")]
    by_norm = {norm(p["name"]): p for p in plugins}
    by_name = {p["name"]: p for p in plugins}

    def entry_for_status(name):
        if name in by_name:
            return by_name[name]
        if name in ALIASES and ALIASES[name] in by_name:
            return by_name[ALIASES[name]]
        return by_norm.get(norm(name), {})

    compat_names = {"build": "build open", "none": "no port", "S": "portable S", "M": "portable M"}

    def plugin_row(name, cat, effort, note):
        e = entry_for_status(name)
        src = source_for(name)
        code = hover_link(src, "yes") if src else "no"
        old_ver, old_date = e.get("version"), iso_date(e.get("last_update"))
        if cat == "run":
            compat = "✅ 1.39"
            our_ver, rest = split_version_note(note)
            if our_ver == "-":
                our_ver = repo_release_tag(src) or "-"
            version = version_arrow(old_ver, our_ver)
            last = repo_last_change(src) if src else "-"
            before = old_date if old_date != "-" and old_date != last else "-"
            note_out = rest if rest else "-"
        else:
            compat = compat_names.get(cat, "blocked")
            if cat.startswith("blocked") and effort and effort not in ("-", "0"):
                compat = "blocked (%s)" % effort
            version = old_ver or "-"
            last, before = old_date, "-"
            note_out = note
        for _a, _b in NOTE_REPLACEMENTS:
            note_out = note_out.replace(_a, _b)
        return (last,
                "| %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
                    html.unescape(name), compat, version or "-", last, before,
                    code, release_link(src),
                    link(e.get("thread", ""), "thread") if e.get("thread") else "-",
                    note_out))

    for key, title in groups:
        o.append(title + "\n")
        o.append("| Plugin | 1.39 | Version | Last change | Change before 1.39 | Code | Download | Support | Note |")
        o.append("|---|---|---|---|---|---|---|---|---|")
        rows = []
        for name, (cat, effort, note) in STATUS.items():
            if cat != key:
                continue
            rows.append(plugin_row(name, cat, effort, note))
        rows.sort(key=lambda r: r[1].lower())
        rows.sort(key=lambda r: (r[0] != "-", r[0]), reverse=True)
        for r in rows:
            o.append(r[1])
        o.append("")

    covered_norms = {norm(k) for k in STATUS}
    covered_norms.update(norm(v) for v in ALIASES.values())
    unassessed = [p for p in plugins
                  if p["name"] not in REPO_ALIAS
                  and norm(p["name"]) not in covered_norms
                  and norm(p["name"]) not in covered_norms]
    unassessed.sort(key=lambda r: norm(r["name"]))
    if unassessed:
        o.append("## 6b. Repository plugins not yet assessed — not tested\n")
        o.append("Repository entries that have no row in the status tables above (and are not aliases of a "
                 "listed plugin). Their 1.39 status is **not tested**; repository version and last-update date "
                 "are copied from the catalog.\n")
        o.append("| Plugin | Source | Support | Repository entry | Note |")
        o.append("|---|---|---|---|---|")
        for r in unassessed:
            name = html.unescape(r["name"])
            src = source_for(name)
            thread = r.get("thread", "")
            entry = "v%s, %s" % (html.unescape(r["version"] or "-"), html.unescape(r["last_update"] or "-"))
            o.append("| %s | %s | %s | %s | not tested |" % (
                name, link(src) if src else "-",
                link(thread, "thread") if thread else "-", entry))
        o.append("")


    o.append("## 7. Not rescuable — separate list\n")
    for key, title in (("blocked-nosource", "### 7.1 No source code exists"),
                       ("blocked-service", "### 7.2 The external service is gone"),
                       ("blocked-native", "### 7.3 Blocked by 32-bit native code")):
        o.append(title + "\n")
        o.append("| Plugin | 1.39 | Version | Last change | Change before 1.39 | Code | Download | Support | Note |")
        o.append("|---|---|---|---|---|---|---|---|---|")
        rows = []
        for name, (cat, effort, note) in STATUS.items():
            if cat != key:
                continue
            rows.append(plugin_row(name, cat, effort, note))
        rows.sort(key=lambda r: r[1].lower())
        rows.sort(key=lambda r: (r[0] != "-", r[0]), reverse=True)
        for r in rows:
            o.append(r[1])
        o.append("")

    o.append("## 8. Recommendations for skin updates\n")
    o.append("**Playbook for the next skins:** [SKIN-PORT-PLAN.md](SKIN-PORT-PLAN.md) - phase model, "
             "tooling, the community tag list and the measured per-skin effort.\n")
    o.append("Before a skin is ported again, its forum category has to be checked - the repository entry "
             "is often older than what the community uses. Findings from this pass:\n")
    o.append("| Skin | What the forum has | Recommendation |")
    o.append("|---|---|---|")
    o.append("| aMPed | [aMPed HD (1920x1080)]"
             "(https://forum.team-mediaportal.com/threads/amped-hd-1920-x-1080-based-on-amped-v3-6-3-2060.132480/) "
             "- a 1080p variant on the same 3.6.3.2060 base, thread active until February 2018; "
             "[Fixes for Amped](https://forum.team-mediaportal.com/threads/fixes-for-amped.138246/) "
             "updated April 2025 | **done in 4.1.0**: the HD layout is merged value by value (11,193 geometry "
             "values, 0 deviations), artwork stays ours; Fixes-for-Amped thread reviewed 15 Dec 2026: no patches/attachments posted, the 2018 Radio Guide/include findings are fixed in 4.1.0.0, the April 2025 MyFilms fanart question is unresolved upstream |")
    o.append("| StreamedMP | active thread *StreamedMP MP x64 support* (October 2025): the standalone EXE "
             "installer refuses MP x64, manual copy works but the mediastream font must be copied to "
             "%Fonts%; source is github.com/damienhaynes/streamedmp (master 2026-05-17, release 3.2.2.0 "
             "2020), the repository entry is 3.2.1.0 from 2017 | **done in 3.2.3**: upstream master "
             "(2026-05-17) ported; four undefined fonts and missing core textures repaired, one "
             "oversized fanart scaled; old plugin DLLs dropped (skin runs without any plugin, "
             "verified with all third-party plugins disabled); worksheet: STREAMEDMP-WORKSHEET.md |")
    o.append("| MayaHD | thread activity November 2024 on 1.6.0.0 | check whether the 2024 posts contain "
             "patches newer than 1.7.0.0 before re-porting |")
    o.append("| LCARS | author asked that his skins are not forked (December 2026); his 11.5 from "
             "November 2023 is already 1920x1080 and loads on 1.39 | use catavolt's own release; the "
             "withdrawn port is not linked or distributed here |")
    o.append("| PureVisionHD | 12.6 released 28 November 2026, the most recently updated skin in the "
             "repository | if we support it, start from 12.6, never from the 2012 branch entries |")
    o.append("| Xtreme | 1.9.0.0 from July 2025 in repository and thread | current, a candidate for the "
             "next port |")
    o.append("")
    o.append("General rule: the *newest in forum* column is the earlier warning system. A skin with an old "
             "repository entry can still be alive - LCARS (2023), Ares (2023), Titan Extended (2024) and "
             "Xtreme (2025) were all wrongly filed as dead in the first version of this list.\n")

    o.append("## 9. Summary\n")
    o.append("| Category | Count |\n|---|---|")
    ported = sum(1 for v in SKIN_STATUS.values() if v.startswith("1.39 (c)"))
    shipped = sum(1 for v in SKIN_STATUS.values() if v.startswith("core"))
    o.append("| Skins ported by this project | %d |" % ported)
    o.append("| Skins shipped with MediaPortal 1.39 | %d |" % shipped)
    o.append("| Other skins in the repository | %d |" % (len(skins) - ported - shipped))
    for key, label in (("run", "Plugins running on 1.39"), ("build", "Plugins building, test open"),
                       ("none", "Plugins needing no port"), ("S", "Portable, S"), ("M", "Portable, M")):
        o.append("| %s | %d |" % (label, sum(1 for v in STATUS.values() if v[0] == key)))
    o.append("| Blocked (no source, dead service, native code) | %d |" %
             sum(1 for v in STATUS.values() if v[0].startswith("blocked")))
    if unassessed:
        o.append("| Repository plugin entries not yet assessed (not tested) | %d |" % len(unassessed))
    o.append("")
    o.append("## 10. How this page is produced\n")
    o.append("Generated from `entries.csv` (one row per repository entry: version, last update, author, "
             "thread, download link), `skindata.csv` (forum category and its newest thread per skin) and "
             "the assessment table in `gen_page2.py`. Regenerating keeps the wiki and the GitHub copy in "
             "sync.\n")

    # compact the skin recommendations table to two columns to keep it narrow in the wiki
    try:
        st_i = o.index("| Skin | What the forum has | Recommendation |")
        en_i = st_i
        while en_i < len(o) and o[en_i].startswith("|"):
            en_i += 1
        compact = ["| Skin | What the forum has and recommendation |", "|---|---|"]
        for line in o[st_i + 2:en_i]:
            parts = [x.strip() for x in line.strip().strip("|").split("|")]
            if len(parts) >= 3:
                compact.append("| %s | %s — %s |" % (parts[0], " — ".join(parts[1:-1]), parts[-1]))
        o[st_i:en_i] = compact
    except ValueError:
        pass

    open(dst, "w", encoding="utf-8").write("\n".join(o))
    print("written:", dst, len("\n".join(o)), "chars")


main()
