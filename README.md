# MediaPortal 1.39 — plugin & skin compatibility overview

Status: **14 December 2026**. Maintained by the MediaPortal 1.39 port work (GitHub: [gheitmann](https://github.com/gheitmann)).

**Wiki version (community-editable):** https://www.team-mediaportal.com/wiki/pages/viewpage.action?pageId=1079115779

## Where the data comes from

Every row was read from the MediaPortal extension repository on 14 December 2026: version, last update, author, support thread and download link come from the entry's own page. Repository links were matched against the GitHub organisation *Mediaportal-Plugin-Team* and the *gheitmann* account, so a link only appears where a repository really exists - a name hit from a text search is not enough. The 1.39 status in the last column is this project's own measurement: built against the 1.39 assemblies, started in the portable 1.39 x86 and x64 clients, checked in `MediaPortal.log`. Where nothing is claimed, nothing was tested.

| Symbol | Meaning |
|---|---|
| **1.39 (c)** | built against 1.39, verified in the x86 and x64 client, package released |
| **core** | part of MediaPortal 1.39 itself |
| **builds** | compiles against 1.39, runtime test open |
| **S / M / L** | effort in person-days: ≤2 / 3–10 / more, or a rewrite |
| **blocked** | no source, dead service, or 32-bit native code inside the MP process |

## 1. Skins — all 42 entries of the repository

| Skin | Version | Last update | Author | Support thread | Repository | 1.39 status |
|---|---|---|---|---|---|---|
| MayaHD | - | 9 October 2014 | dlarge500 | [thread](https://forum.team-mediaportal.com/threads/mayahd-1-2-0-0-final-17-07-2012-for-mp-1-2-x.109472/#post-883456) | [github.com/gheitmann/MayaHD](https://github.com/gheitmann/MayaHD) | 1.39 (c) 1.8.0.0 |
| Xtreme | 1.9.0.0 | 7 July 2025 | marduk65 | [thread](https://forum.team-mediaportal.com/threads/themes-mods-addons-for-skin-xtreme.112445) | - | not tested |
| Fidelity Skin | 1.4.0.0 | 6 October 2011 | Harley | - | - | not tested |
| StreamedMP | 3.2.1.0 | 4 November 2017 | ltfearme | - | - | not tested |
| Maya Skin | 1.0 | 30 October 2010 | dlarge500 | - | - | not tested |
| Xface Skin | 1.9 | 30 October 2010 | Harley | - | - | not tested |
| Black &amp; White 1080 | 1.6 | 30 October 2010 | aj1405 | - | - | not tested |
| BleazleWide 8.1.1.0 | 8.1.1.0 | 30 October 2010 | Bleazle | - | - | not tested |
| Athena | 1.1.0.0 | 3 June 2014 | wizard123 | - | - | not tested |
| aMPed | 3.6.3 | 3 January 2015 | CyberSimian | - | [github.com/gheitmann/aMPed](https://github.com/gheitmann/aMPed) | 1.39 (c) 4.0.5 |
| StreamedMP MOD | 3.1.0.3495 | 29 February 2016 | m3rcury | [thread](https://forum.team-mediaportal.com/threads/mod-movingpictures-tvseries-layouts.86305) | - | not tested |
| PureVisionHD 1080 | 12.6 | 28 November 2026 | catavolt | [thread](https://forum.team-mediaportal.com/threads/purevisionhd-16-9.28714) | [github.com/Mediaportal-Plugin-Team/PureVisionHD](https://github.com/Mediaportal-Plugin-Team/PureVisionHD) | not tested |
| PureVisionHD Xmas Edition | 12.6 | 28 November 2026 | catavolt | [thread](https://forum.team-mediaportal.com/threads/purevisionhd-1080.28714) | [github.com/Mediaportal-Plugin-Team/PureVisionHD](https://github.com/Mediaportal-Plugin-Team/PureVisionHD) | not tested |
| Titan Extended | 5.0.1.5 | 26 March 2024 | ncoH | - | [github.com/Mediaportal-Plugin-Team/Titan](https://github.com/Mediaportal-Plugin-Team/Titan) | not tested |
| CLR | 1.1 | 25 October 2010 | cul8er | - | - | not tested |
| PureVisionHD Metro | 5.1.1 | 25 January 2012 | catavolt | - | [github.com/Mediaportal-Plugin-Team/PureVisionHD](https://github.com/Mediaportal-Plugin-Team/PureVisionHD) | not tested |
| StreamedMP HD Theme | - | 24 March 2013 | m3rcury | [thread](https://forum.team-mediaportal.com/threads/theme-streamedmp-hd.114964) | - | not tested |
| PureVision | 5.1 | 24 January 2012 | catavolt | - | [github.com/Mediaportal-Plugin-Team/PureVisionHD](https://github.com/Mediaportal-Plugin-Team/PureVisionHD) | not tested |
| PureVisionHD Blue | 5.1 | 24 January 2012 | catavolt | - | [github.com/Mediaportal-Plugin-Team/PureVisionHD](https://github.com/Mediaportal-Plugin-Team/PureVisionHD) | not tested |
| Black Glass Nova | 1.5.0 | 23 December 2011 | Tgx | - | [github.com/Mediaportal-Plugin-Team/BlackGlass](https://github.com/Mediaportal-Plugin-Team/BlackGlass) | not tested |
| Xmas AddOn for Default wide skin | 2011 | 22 December 2011 | ysmp | - | - | not tested |
| Avallanche | 1.6.0.9 | 2 November 2014 | sweborn | [thread](https://forum.team-mediaportal.com/threads/avallanche-a-skin-based-on-avalon.119852) | - | not tested |
| LCARS | 11.5 | 18 November 2023 | catavolt | [thread](https://forum.team-mediaportal.com/threads/lcars-wide-16-9.33815) | - | not tested |
| DefaultWide HD | 1.4 | 18 May 2015 | catavolt | [thread](https://forum.team-mediaportal.com/threads/defaultwide-hd.128001) | [github.com/Mediaportal-Plugin-Team/DefaultWideHD](https://github.com/Mediaportal-Plugin-Team/DefaultWideHD) | core (liegt 1.39 bei) |
| PureVisionHD Horizon | 5.2 | 18 March 2012 | catavolt | - | [github.com/Mediaportal-Plugin-Team/PureVisionHD](https://github.com/Mediaportal-Plugin-Team/PureVisionHD) | not tested |
| TITANIUS | 1.7.0.0 | 18 July 2015 | powermarcel10 | - | [github.com/gheitmann/Titanius](https://github.com/gheitmann/Titanius) | 1.39 (c) 1.8.0.x |
| Frames | 1.4.2 | 17 November 2013 | Lbr_Lion | - | - | not tested |
| Reflex Skin | 0.0.0.161 | 17 June 2012 | pilehave | [thread](https://forum.team-mediaportal.com/threads/skin-preview-reflex.107951) | - | not tested |
| Ares | 1.0.11.0 | 16 May 2023 | wizard123 | - | [github.com/Mediaportal-Plugin-Team/Ares](https://github.com/Mediaportal-Plugin-Team/Ares) | not tested |
| Apollo | 1.1.0.0 | 15 March 2016 | wizard123 | [thread](https://forum.team-mediaportal.com/threads/apollo-for-mediaportal-1.130802) | [github.com/gheitmann/Apollo](https://github.com/gheitmann/Apollo) | 1.39 (c) 1.2.0 |
| Xmas AddOn for Defaut (4x3) skin | 2011 | 13 December 2011 | ysmp | - | - | not tested |
| Mustayaluca | 0.6.2.0 | 12 January 2014 | dlarge500 | - | - | not tested |
| PureVisionHD | 5.2 | 10 July 2012 | catavolt | - | [github.com/Mediaportal-Plugin-Team/PureVisionHD](https://github.com/Mediaportal-Plugin-Team/PureVisionHD) | not tested |
| Xtreme eXtension Pack | 1.3.0.0 | 10 April 2018 | marduk65 | - | - | not tested |
| Weather Backdrops for BleazleWide V8.1 | 1 | 1 November 2010 | Bleazle | - | - | not tested |
| Avalon Skin | 1.5.2.0 | 1 January 2015 | dlarge500 | - | - | not tested |
| Black Glass | 2.8.1 | 1 January 2012 | Tgx | - | [github.com/Mediaportal-Plugin-Team/BlackGlass](https://github.com/Mediaportal-Plugin-Team/BlackGlass) | not tested |
| Black Glass HD | 2.8.1 | 1 January 2012 | Tgx | - | [github.com/Mediaportal-Plugin-Team/BlackGlass](https://github.com/Mediaportal-Plugin-Team/BlackGlass) | not tested |
| Black Glass Nova HD | 1.5.0 | - | Tgx | - | [github.com/Mediaportal-Plugin-Team/BlackGlass](https://github.com/Mediaportal-Plugin-Team/BlackGlass) | not tested |
| X-Factor | - | - | cul8er | - | - | not tested |
| Original Weather Logo(s)Pack | 1.0.0.0 | - | RicDigital | - | - | not tested |
| Four2Three | 1.0 | - | catavolt | [thread](https://forum.team-mediaportal.com/threads/support-thread-for-four2three.132766/#post-1161491) | - | not tested |
## 2. Plugins running on MediaPortal 1.39

| Plugin | Repository | Support thread | Effort | Note |
|---|---|---|---|---|
| My Lyrics | [github.com/gheitmann/MyLyrics](https://github.com/gheitmann/MyLyrics) | - | - | 2.2.2.311, x86 + x64 |
| IMDb+ | [github.com/gheitmann/IMDbPlus](https://github.com/gheitmann/IMDbPlus) | - | - | 2.1.0.581, braucht Moving Pictures |
| Trailers | [github.com/gheitmann/Trailers](https://github.com/gheitmann/Trailers) | [thread](https://forum.team-mediaportal.com/threads/new-trailers-plugin.122644) | - | 1.3.5.126, braucht OnlineVideos |
| Fanart Handler | [github.com/gheitmann/FanartHandler](https://github.com/gheitmann/FanartHandler) | - | - | 4.0.5.999 |
| Latest Media Handler | [github.com/gheitmann/LatestMediaHandler](https://github.com/gheitmann/LatestMediaHandler) | - | - | 2.5.0.2026 |
| WifiRemote | [github.com/gheitmann/WifiRemote](https://github.com/gheitmann/WifiRemote) | - | - | 0.8.5.2026 |
| MyShares | [github.com/gheitmann/MyShares](https://github.com/gheitmann/MyShares) | - | - | 0.1.1.0 |
| MyMenu | [github.com/gheitmann/MyMenu](https://github.com/gheitmann/MyMenu) | - | - | 1.5.0.0 |
| MySleepTimer | [github.com/gheitmann/MySleepTimer](https://github.com/gheitmann/MySleepTimer) | [thread](https://forum.team-mediaportal.com/threads/mysleeptimer.47353) | - | 2.0.3.0 |
| Audio Switcher | [github.com/gheitmann/AudioSwitcher](https://github.com/gheitmann/AudioSwitcher) | [thread](https://forum.team-mediaportal.com/threads/audio-switcher-easily-change-audio-device-via-context-menu-using-remote-key.134209) | - | 1.1.3.5 |
| Video Background Auto Switcher | [github.com/gheitmann/VideoBackgroundAutoSwitcher](https://github.com/gheitmann/VideoBackgroundAutoSwitcher) | - | - | 1.0.5.1 |
| OnlineVideos | [github.com/MediaPortal/mp-onlinevideos2](https://github.com/MediaPortal/mp-onlinevideos2) | - | - | 2.9.2, Abhaengigkeit von Trailers |
| World Clock | [github.com/gheitmann/WorldClock](https://github.com/gheitmann/WorldClock) | - | - | 2.0.0, Neubau |
| World News | [github.com/gheitmann/WorldNews](https://github.com/gheitmann/WorldNews) | [thread](https://forum.team-mediaportal.com/threads/worldnews-plugin-v0-9-0-for-mediaportal-1-6-0-and-higher.127765) | - | 2.1.0 |
| World Places | [github.com/gheitmann/WorldPlaces](https://github.com/gheitmann/WorldPlaces) | [thread](https://forum.team-mediaportal.com/threads/worldplaces-plugin-v0-5-0-for-mediaportal-1-6-0-and-higher.130597) | - | 2.1.5, Webcam-Quelle tot |
| Volume Control | [github.com/gheitmann/VolumeControl](https://github.com/gheitmann/VolumeControl) | - | - | 1.0.1 |
| VoiceMemo | [github.com/gheitmann/VoiceMemo](https://github.com/gheitmann/VoiceMemo) | [thread](https://forum.team-mediaportal.com/threads/voicememo-plugin-v1-0-0-for-mediaportal-1-2-0-and-higher.98560) | - | 1.0.1 |
| HTPCInfo | [github.com/gheitmann/HTPCInfo](https://github.com/gheitmann/HTPCInfo) | - | - | 2.0.7 |
| Bing Image | [github.com/gheitmann/BingImage](https://github.com/gheitmann/BingImage) | - | - | eigener Port |
| MailTip | [github.com/gheitmann/MailTip](https://github.com/gheitmann/MailTip) | [thread](https://forum.team-mediaportal.com/threads/mailtip-plugin-v0-3-13-for-mediaportal-1-3-0-and-higher.123070) | - | eigener Port |
| MediaTip | [github.com/gheitmann/MediaTip](https://github.com/gheitmann/MediaTip) | - | - | eigener Port |
| Power Control | [github.com/gheitmann/PowerControl](https://github.com/gheitmann/PowerControl) | - | - | eigener Port |
| Screen Control | [github.com/gheitmann/ScreenControl](https://github.com/gheitmann/ScreenControl) | - | - | eigener Port |
| Sleep Control | [github.com/gheitmann/SleepControl](https://github.com/gheitmann/SleepControl) | - | - | eigener Port |
| ShowTimes | [github.com/gheitmann/ShowTimes](https://github.com/gheitmann/ShowTimes) | - | - | eigener Port |
| APOD | [github.com/gheitmann/APODPlugin](https://github.com/gheitmann/APODPlugin) | [thread](https://forum.team-mediaportal.com/threads/apod-astronomy-picture-of-the-day-plugin.117456) | - | eigener Port |
| GUIWikipedia | [github.com/gheitmann/GUIWikipedia](https://github.com/gheitmann/GUIWikipedia) | - | - | eigener Port |
| Extensions | [github.com/Mediaportal-Plugin-Team/mpei-plugin](https://github.com/Mediaportal-Plugin-Team/mpei-plugin) | - | - | MPEI 1.6.0.7 |
| LogoManager | [github.com/gheitmann/logomanager-php](https://github.com/gheitmann/logomanager-php) | [thread](https://forum.team-mediaportal.com/threads/logomanager-0-0-0-4-23-12-2013.119376) | - | eigener Port |

## 3. Builds against 1.39, runtime test still open

| Plugin | Repository | Support thread | Effort | Note |
|---|---|---|---|---|
| Ares | [github.com/Mediaportal-Plugin-Team/Ares](https://github.com/Mediaportal-Plugin-Team/Ares) | - | - | baut 0 Fehler |
| TVServerKodi | [github.com/Mediaportal-Plugin-Team/TVServerKodi](https://github.com/Mediaportal-Plugin-Team/TVServerKodi) | - | - | baut 0 Fehler, braucht TV-Server |
| Schedules Direct | [github.com/Mediaportal-Plugin-Team/mediaportal-schedulesdirect](https://github.com/Mediaportal-Plugin-Team/mediaportal-schedulesdirect) | - | - | baut 0 Fehler, braucht TV-Server |
| TV-Movie EPG Import++ | [github.com/Mediaportal-Plugin-Team/TV-Movie-EPG-Import-PP](https://github.com/Mediaportal-Plugin-Team/TV-Movie-EPG-Import-PP) | - | - | baut 0 Fehler |
| Global Music Search | [github.com/Mediaportal-Plugin-Team/global-music-search](https://github.com/Mediaportal-Plugin-Team/global-music-search) | - | - | baut 0 Fehler |
| MultiShortcut | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MultiShortcut/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MultiShortcut/) | - | - | baut, braucht Config-Section je Instanz |
| InfoService | [github.com/Mediaportal-Plugin-Team/InfoService](https://github.com/Mediaportal-Plugin-Team/InfoService) | - | - | baut nach Ausschluss einer Debug-Datei |
| SubCentral | [github.com/Mediaportal-Plugin-Team/subcentral](https://github.com/Mediaportal-Plugin-Team/subcentral) | - | - | baut nach NuGet-Restore |
| Subtitle Downloader | [github.com/Mediaportal-Plugin-Team/subtitledownloader](https://github.com/Mediaportal-Plugin-Team/subtitledownloader) | [thread](https://forum.team-mediaportal.com/threads/subtitledownloader.71651) | - | baut nach NuGet-Restore |

## 4. No port needed

| Plugin | Repository | Support thread | Effort | Note |
|---|---|---|---|---|
| PowerScheduler++ | [github.com/MediaPortal/MediaPortal-1](https://github.com/MediaPortal/MediaPortal-1) | - | 0 | seit MP 1.5 im Kern |
| World Weather Lite | - | [thread](https://forum.team-mediaportal.com/threads/worldweather-lite.115486) | 0 | liegt 1.39-x64 bei (AnyCPU) |
| HTPCInfo Gauge Image Creator | [github.com/gheitmann/HTPCInfo](https://github.com/gheitmann/HTPCInfo) | [thread](https://forum.team-mediaportal.com/threads/htpcinfo-plugin-v1-11-3-for-mediaportal-1-3-0-and-higher.68791) | 0 | Standalone-EXE ohne MP-Bezug |
| MPTagThat | [github.com/MediaPortal/MPTagThat-2](https://github.com/MediaPortal/MPTagThat-2) | - | 0 | eigenstaendig, kein MP-Plugin |
| HTPCInfo TVServer Monitor | [github.com/gheitmann/HTPCInfo](https://github.com/gheitmann/HTPCInfo) | - | 0 | Funktion in HTPCInfo 2.x |

## 5. Portable with small effort (S, ≤ 2 person-days)

| Plugin | Repository | Support thread | Effort | Note |
|---|---|---|---|---|
| MovPicNFO | [github.com/Scrounger/movpicnfo](https://github.com/Scrounger/movpicnfo) | [thread](https://forum.team-mediaportal.com/threads/movpicnfo-v-1-0-1-1.108725) | S-M | SQLite managed, MP-Schema pruefen |
| EPG Cleaner & Schedule Repair | - | - | S-M | oeffentlicher Hook ITvServerEvent |
| ComSkip Monitored | [github.com/erikkaashoek/Comskip](https://github.com/erikkaashoek/Comskip) | [thread](https://forum.team-mediaportal.com/threads/comskipmonitored-tvserver-plugin.107127) | S | Neubau: Queue + Process.Start |
| SkinInfo | - | - | S | Neubau, Datum/Zeit-Tags |
| NetworkDriveReconnector | - | - | S | Neubau mit WNetAddConnection2 |
| Update Control | - | - | S | WUApiLib, Adminrechte, geringer Nutzen |
| MyPrograms | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyPrograms/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyPrograms/) | - | S-M | WindowPluginBase + Texture-Umbau |
| Intelligent Frame Correction | [github.com/Marvman/intelligent-frame-correction](https://github.com/Marvman/intelligent-frame-correction) | - | S-M | Blackbar-Scanner gegen 1.39 |
| World Weather | - | - | S-M | reduziert: wenige Provider, tote ersetzen |
| mpNZB | [github.com/Shukuyen/mpNZB](https://github.com/Shukuyen/mpNZB) | - | S-M | SABnzbd-API lebt, Feeds tot |

## 6. Portable with medium effort (M, 3–10 person-days)

| Plugin | Repository | Support thread | Effort | Note |
|---|---|---|---|---|
| TVWishList | [github.com/huha001/TvWishList](https://github.com/huha001/TvWishList) | - | M | kein externer Dienst, nur EPG/DB |
| TsBufferExtractor | [github.com/regeszter/TsBufferExtractor](https://github.com/regeszter/TsBufferExtractor) | [thread](https://forum.team-mediaportal.com/threads/tsbufferextractor-plugin-for-tvserver.125776) | M | TvController + Remoting 9998 gegen x64 |
| MPCleaner | [github.com/m3rcury/MPCleaner](https://github.com/m3rcury/MPCleaner) | [thread](https://forum.team-mediaportal.com/threads/mpcleaner-plugin-to-delete-images-from-your-thumbs-folder-that-are-no-longer-in-use.108953) | M | SQLite-Interop x86 -> MP-SQLite |
| RadioTime | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/RadioTime/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/RadioTime/) | - | M | Quelle 2009, TuneIn-OPDL lebt |
| My Films | [github.com/GuzziMP/my-films](https://github.com/GuzziMP/my-films) | - | L | MTN/ffmpeg-x86 im Prozess |

## 7. Not rescuable — separate list

### 7.1 No source code exists

| Plugin | Repository | Support thread | Note |
|---|---|---|---|
| TVAnytime | no repository | [thread](https://forum.team-mediaportal.com/threads/plugin-tvanytime.117439) | keine Quelle, x86-SQLite + IMDb |
| WTV Organizer | no repository | - | keine Quelle, TheTVDB v1 tot |
| Media Slayer | no repository | - | keine Quelle, Encoder-Orchestrierung |
| World Weather (original) | no repository | - | nur Binaerpaket |

### 7.2 The external service is gone

| Plugin | Repository | Support thread | Note |
|---|---|---|---|
| BrowseTheWeb | [github.com/Mediaportal-Plugin-Team/BrowseTheWeb](https://github.com/Mediaportal-Plugin-Team/BrowseTheWeb) | - | GeckoFX 45 nur 32-Bit |
| MyVideoRedo | [github.com/bpohvoodoo/MPVideoRedo5](https://github.com/bpohvoodoo/MPVideoRedo5) | - | VideoReDo eingestellt |
| My Anime 3 | [github.com/ShokoAnime/MyAnime3](https://github.com/ShokoAnime/MyAnime3) | [thread](https://forum.team-mediaportal.com/threads/my-anime-3.107475) | Repo archiviert, Shoko/TVDB v1 |
| Clickfinder ProgramGuide | [github.com/Scrounger/clickfinder-programguide](https://github.com/Scrounger/clickfinder-programguide) | [thread](https://forum.team-mediaportal.com/threads/clickfinder-programguide-1-0-0-0-beta.108586/#post-872542) | Jet-OLEDB nur 32-Bit |

### 7.3 Blocked by 32-bit native code

| Plugin | Repository | Support thread | Note |
|---|---|---|---|
| Burner | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Burner/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Burner/) | - | madlldlib/MediaInfo/Cygwin im Prozess |
| mvCentral | [github.com/trevornicholls/mvcentral](https://github.com/trevornicholls/mvcentral) | - | MediaInfo x86 mitgeliefert |
| CECRemote | [github.com/tuomas-k/CECRemote](https://github.com/tuomas-k/CECRemote) | [thread](https://forum.team-mediaportal.com/threads/cecremote-control-mediaportal-using-your-tvs-remote.114029) | libcec/LibCecSharp x86 |
| AtmoLight | [github.com/ambilight-4-mediaportal/AtmoLight](https://github.com/ambilight-4-mediaportal/AtmoLight) | - | SlimDX x86 -> SharpDX |

## 8. Summary

| Category | Count |
|---|---|
| Skins ported by this project | 5 |
| Skins shipped with MediaPortal 1.39 | 2 |
| Other skins in the repository | 35 |
| Plugins running on 1.39 | 29 |
| Plugins building, test open | 9 |
| Plugins needing no port | 5 |
| Portable, S | 10 |
| Portable, M | 5 |
| Blocked (no source / dead service / native) | 12 |

## 9. Skill and tooling

The list is generated from `entries.csv` (one row per repository entry with version, last update, author, thread and download link) plus the curated assessment in `gen_page.py`. Both live next to this file, so the page can be regenerated whenever the repository changes.
