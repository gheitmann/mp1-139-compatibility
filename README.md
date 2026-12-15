# MediaPortal 1.39 — plugin & skin compatibility overview

Status: **15 December 2026**. Maintained by the MediaPortal 1.39 port work (GitHub: [gheitmann](https://github.com/gheitmann)).

**Wiki version (community-editable):** https://www.team-mediaportal.com/wiki/display/MediaPortal1/MediaPortal+1.39+%E2%80%93+Plugin+and+Skin+Compatibility
(short link: https://www.team-mediaportal.com/wiki/x/AwBSQ)

## Where the data comes from

Every row is based on the MediaPortal extension repository, re-read on 15 December 2026 (all 314 listings: 184 plugins, 42 skins, 88 logos/HTPC tools/MP2 entries outside this page): version, last update, author, support thread and download link come from the entry's own page. The support column falls back to the entry's forum category when no single main thread exists. The *newest in forum* column comes from the RSS feed of that category, so a skin whose repository entry is old but whose thread is active is visible as such. Repository links were matched against the GitHub organisation *Mediaportal-Plugin-Team* and the *gheitmann* account; a name hit from a plain text search is not enough, and every external source in the list was checked with an HTTP request. The 1.39 column is this project's own measurement: built against the 1.39 assemblies, started in the portable x86 and x64 clients, checked in `MediaPortal.log`. Where nothing is claimed, nothing was tested.

| Symbol | Meaning |
|---|---|
| **1.39 (c)** | built against 1.39, verified in the x86 and x64 client, package released |
| **core** | part of MediaPortal 1.39 itself |
| **builds** | compiles against 1.39, runtime test open |
| **S / M / L** | effort in person-days: up to 2 / 3 to 10 / more, or a rewrite |
| **blocked** | no source, dead service, or 32-bit native code inside the MP process |

## 1. Skins — all 42 entries of the repository

| Skin | Version | Last update | Author | Support | Newest in forum | Repository | 1.39 status |
|---|---|---|---|---|---|---|---|
| PureVisionHD 1080 | 12.6 | 28 November 2026 | catavolt | [thread](https://forum.team-mediaportal.com/threads/purevisionhd-16-9.28714) | 2026-11-28 PureVisionHD 1080 | [github.com/Mediaportal-Plugin-Team/PureVisionHD](https://github.com/Mediaportal-Plugin-Team/PureVisionHD) | not tested |
| PureVisionHD Xmas Edition | 12.6 | 28 November 2026 | catavolt | [thread](https://forum.team-mediaportal.com/threads/purevisionhd-1080.28714) | 2026-11-28 PureVisionHD 1080 | [github.com/Mediaportal-Plugin-Team/PureVisionHD](https://github.com/Mediaportal-Plugin-Team/PureVisionHD) | not tested |
| PureVision | 5.1 | 24 January 2012 | catavolt | [forum](https://forum.team-mediaportal.com/forums/purevision.258/) | 2026-11-28 PureVisionHD 1080 | [github.com/Mediaportal-Plugin-Team/PureVisionHD](https://github.com/Mediaportal-Plugin-Team/PureVisionHD) | not tested |
| PureVisionHD Blue | 5.1 | 24 January 2012 | catavolt | [forum](https://forum.team-mediaportal.com/forums/purevision.258/) | 2026-11-28 PureVisionHD 1080 | [github.com/Mediaportal-Plugin-Team/PureVisionHD](https://github.com/Mediaportal-Plugin-Team/PureVisionHD) | not tested |
| PureVisionHD Horizon | 5.2 | 18 March 2012 | catavolt | [forum](https://forum.team-mediaportal.com/forums/purevision.258/) | 2026-11-28 PureVisionHD 1080 | [github.com/Mediaportal-Plugin-Team/PureVisionHD](https://github.com/Mediaportal-Plugin-Team/PureVisionHD) | not tested |
| PureVisionHD Metro | 5.1.1 | 25 January 2012 | catavolt | [forum](https://forum.team-mediaportal.com/forums/purevision.258/) | 2026-11-28 PureVisionHD 1080 | [github.com/Mediaportal-Plugin-Team/PureVisionHD](https://github.com/Mediaportal-Plugin-Team/PureVisionHD) | not tested |
| PureVisionHD | 5.2 | 10 July 2012 | catavolt | [forum](https://forum.team-mediaportal.com/forums/purevision.258/) | 2026-11-28 PureVisionHD 1080 | [github.com/Mediaportal-Plugin-Team/PureVisionHD](https://github.com/Mediaportal-Plugin-Team/PureVisionHD) | not tested |
| StreamedMP | 3.2.1.0 | 4 November 2017 | ltfearme | [forum](https://forum.team-mediaportal.com/forums/streamedmp.301/) | 2025-10-23 StreamedMP MP x64 support | [github.com/gheitmann/StreamedMP](https://github.com/gheitmann/StreamedMP) | 1.39 (c) 3.2.3 |
| StreamedMP MOD | 3.1.0.3495 | 29 February 2016 | m3rcury | [thread](https://forum.team-mediaportal.com/threads/mod-movingpictures-tvseries-layouts.86305) | 2025-10-23 StreamedMP MP x64 support | [github.com/gheitmann/StreamedMP](https://github.com/gheitmann/StreamedMP) | not tested |
| StreamedMP HD Theme | - | 24 March 2013 | m3rcury | [thread](https://forum.team-mediaportal.com/threads/theme-streamedmp-hd.114964) | 2025-10-23 StreamedMP MP x64 support | [github.com/gheitmann/StreamedMP](https://github.com/gheitmann/StreamedMP) | not tested |
| Xtreme | 1.9.0.0 | 7 July 2025 | marduk65 | [thread](https://forum.team-mediaportal.com/threads/themes-mods-addons-for-skin-xtreme.112445) | 2025-07-07 Skin Xtreme (Widescreen 16:9) **** 07/07/... | [github.com/gheitmann/Xtreme](https://github.com/gheitmann/Xtreme) | 1.39 (c) 1.9.1 |
| Xtreme eXtension Pack | 1.3.0.0 | 10 April 2018 | marduk65 | [forum](https://forum.team-mediaportal.com/forums/xtreme.687/) | 2025-07-07 Skin Xtreme (Widescreen 16:9) **** 07/07/... | [github.com/gheitmann/Xtreme](https://github.com/gheitmann/Xtreme) | not tested |
| aMPed | 3.6.3 | 3 January 2015 | CyberSimian | [forum](https://forum.team-mediaportal.com/forums/amped.495/) | 2025-04-06 Fixes for Amped | [github.com/gheitmann/aMPed](https://github.com/gheitmann/aMPed) | 1.39 (c) 4.1.0 (1080p) |
| MayaHD | - | 9 October 2014 | dlarge500 | [thread](https://forum.team-mediaportal.com/threads/mayahd-1-2-0-0-final-17-07-2012-for-mp-1-2-x.109472/#post-883456) | 2024-11-14 MayaHD 1.6.0.0 stable ***09.10.2014*** fo... | [github.com/gheitmann/MayaHD](https://github.com/gheitmann/MayaHD) | 1.39 (c) 1.8.0.0 |
| Maya Skin | 1.0 | 30 October 2010 | dlarge500 | [forum](https://forum.team-mediaportal.com/forums/maya.520/) | 2024-11-14 MayaHD 1.6.0.0 stable ***09.10.2014*** fo... | - | not tested |
| Avallanche | 1.6.0.9 | 2 November 2014 | sweborn | [thread](https://forum.team-mediaportal.com/threads/avallanche-a-skin-based-on-avalon.119852) | 2023-01-01 AvallancheAddict (an Avallanche Theme) - ... | [github.com/gheitmann/Avallanche](https://github.com/gheitmann/Avallanche) | 1.39 (c) 1.6.1.0 |
| Apollo | 1.1.0.0 | 15 March 2016 | wizard123 | [thread](https://forum.team-mediaportal.com/threads/apollo-for-mediaportal-1.130802) | 2022-11-30 Mods | [github.com/gheitmann/Apollo](https://github.com/gheitmann/Apollo) | 1.39 (c) 1.2.0 |
| Mustayaluca | 0.6.2.0 | 12 January 2014 | dlarge500 | [forum](https://forum.team-mediaportal.com/forums/mustayaluca.665/) | 2021-08-24 Mustayaluca 0.6.2.0 Final (12/01/2014 MP ... | [github.com/gheitmann/Mustayaluca](https://github.com/gheitmann/Mustayaluca) | 1.39 (c) 0.6.3.0 |
| Frames | 1.4.2 | 17 November 2013 | Lbr_Lion | [forum](https://forum.team-mediaportal.com/forums/frames.640/) | 2021-03-05 Frames for MediaPortal 1.4.0 and higher | - | not tested |
| Avalon Skin | 1.5.2.0 | 1 January 2015 | dlarge500 | [forum](https://forum.team-mediaportal.com/forums/avalon.553/) | 2019-01-28 Avalon 1.5.2.0 ***01-01-15*** for MP 1.10.0 | [github.com/gheitmann/Avalon](https://github.com/gheitmann/Avalon) | 1.39 (c) 1.5.3.0 |
| TITANIUS | 1.7.0.0 | 18 July 2015 | powermarcel10 | [forum](https://forum.team-mediaportal.com/forums/titanius.674/) | 2018-04-07 Homescreen tile labels are offset | [github.com/gheitmann/Titanius](https://github.com/gheitmann/Titanius) | 1.39 (c) 1.8.0.x |
| Black Glass | 2.8.1 | 1 January 2012 | Tgx | [forum](https://forum.team-mediaportal.com/forums/black-glass.456/) | 2016-01-30 TV Series new/unwatched overlay not showi... | [github.com/Mediaportal-Plugin-Team/BlackGlass](https://github.com/Mediaportal-Plugin-Team/BlackGlass) | not tested |
| Black Glass Nova | 1.5.0 | 23 December 2011 | Tgx | [forum](https://forum.team-mediaportal.com/forums/black-glass.456/) | 2016-01-30 TV Series new/unwatched overlay not showi... | [github.com/Mediaportal-Plugin-Team/BlackGlass](https://github.com/Mediaportal-Plugin-Team/BlackGlass) | not tested |
| Black Glass Nova HD | 1.5.0 | - | Tgx | [forum](https://forum.team-mediaportal.com/forums/black-glass.456/) | 2016-01-30 TV Series new/unwatched overlay not showi... | [github.com/Mediaportal-Plugin-Team/BlackGlass](https://github.com/Mediaportal-Plugin-Team/BlackGlass) | not tested |
| Black Glass HD | 2.8.1 | 1 January 2012 | Tgx | [forum](https://forum.team-mediaportal.com/forums/black-glass.456/) | 2016-01-30 TV Series new/unwatched overlay not showi... | [github.com/Mediaportal-Plugin-Team/BlackGlass](https://github.com/Mediaportal-Plugin-Team/BlackGlass) | not tested |
| Athena | 1.1.0.0 | 3 June 2014 | wizard123 | [forum](https://forum.team-mediaportal.com/forums/athena.672/) | 2015-05-13 General Talk | - | not tested |
| BleazleWide 8.1.1.0 | 8.1.1.0 | 30 October 2010 | Bleazle | [forum](https://forum.team-mediaportal.com/forums/bleazle.311/) | 2015-02-20 BleazleWide V8.1.1.0 for MP 1.1.x | - | not tested |
| Weather Backdrops for BleazleWide V8.1 | 1 | 1 November 2010 | Bleazle | [forum](https://forum.team-mediaportal.com/forums/bleazle.311/) | 2015-02-20 BleazleWide V8.1.1.0 for MP 1.1.x | - | not tested |
| X-Factor | - | - | cul8er | [forum](https://forum.team-mediaportal.com/forums/x-factor.316/) | 2014-06-12 x-factor 2 modification | - | not tested |
| Black &amp; White 1080 | 1.6 | 30 October 2010 | aj1405 | [forum](https://forum.team-mediaportal.com/forums/black-white-1080p.286/) | 2013-08-13 Black &amp; White 1080 v1.6 | - | not tested |
| Fidelity Skin | 1.4.0.0 | 6 October 2011 | Harley | [forum](https://forum.team-mediaportal.com/forums/fidelity.527/) | 2013-04-03 Fidelity version 1.5 (Unofficial) | - | not tested |
| Xface Skin | 1.9 | 30 October 2010 | Harley | [forum](https://forum.team-mediaportal.com/forums/xface.251/) | 2012-07-24 Xface Version 1.9 ready for download 27.7... | - | not tested |
| Titan Extended | 5.0.1.5 | 26 March 2024 | ncoH | [forum](https://forum.team-mediaportal.com/forums/titan-skin-feedback.644/) | - | [github.com/gheitmann/TitanExtended](https://github.com/gheitmann/TitanExtended) | 1.39 (c) 5.0.1.6 |
| LCARS | 11.5 | 18 November 2023 | catavolt | [thread](https://forum.team-mediaportal.com/threads/lcars-wide-16-9.33815) | - | - | author maintains it - use his release |
| Ares | 1.0.11.0 | 16 May 2023 | wizard123 | [forum](https://forum.team-mediaportal.com/forums/ares-skin-feedback.716/) | - | [github.com/gheitmann/Ares](https://github.com/gheitmann/Ares) | 1.39 (c) 1.4.0.999 |
| CLR | 1.1 | 25 October 2010 | cul8er | [forum](https://forum.team-mediaportal.com/forums/mediaportal-1-skins.50/) | - | - | not tested |
| Reflex Skin | 0.0.0.161 | 17 June 2012 | pilehave | [thread](https://forum.team-mediaportal.com/threads/skin-preview-reflex.107951) | - | - | not tested |
| DefaultWide HD | 1.4 | 18 May 2015 | catavolt | [thread](https://forum.team-mediaportal.com/threads/defaultwide-hd.128001) | - | [github.com/Mediaportal-Plugin-Team/DefaultWideHD](https://github.com/Mediaportal-Plugin-Team/DefaultWideHD) | core (ships with 1.39) |
| Xmas AddOn for Default wide skin | 2011 | 22 December 2011 | ysmp | [forum](https://forum.team-mediaportal.com/forums/default-skins-feedback.541/) | - | - | not tested |
| Xmas AddOn for Defaut (4x3) skin | 2011 | 13 December 2011 | ysmp | [forum](https://forum.team-mediaportal.com/forums/default-skins-feedback.541/) | - | - | not tested |
| Original Weather Logo(s)Pack | 1.0.0.0 | - | RicDigital | [forum](https://forum.team-mediaportal.com/forums/mediaportal-1-skins.50/) | - | - | not tested |
| Four2Three | 1.0 | - | catavolt | [thread](https://forum.team-mediaportal.com/threads/support-thread-for-four2three.132766/#post-1161491) | - | - | not tested |
## 2. Plugins running on MediaPortal 1.39

| Plugin | Source | Support | Effort | Note |
|---|---|---|---|---|
| My Lyrics | [github.com/gheitmann/MyLyrics](https://github.com/gheitmann/MyLyrics) | - | - | 2.2.2.311, x86 and x64 verified |
| IMDb+ | [github.com/gheitmann/IMDbPlus](https://github.com/gheitmann/IMDbPlus) | - | - | 2.1.0.581, needs Moving Pictures |
| MP-TVSeries | [github.com/gheitmann/MP-TVSeries](https://github.com/gheitmann/MP-TVSeries) | - | - | 4.5.1.999 (port of master 4.5.1.764), x86 and x64 verified |
| Trakt | [github.com/gheitmann/Trakt](https://github.com/gheitmann/Trakt) | - | S | 6.0.7.999 (based on 6.0.7.466), loads in x86 and x64 |
| Moving Pictures | [github.com/gheitmann/MovingPictures](https://github.com/gheitmann/MovingPictures) | - | S | 1.9.0.1 (upstream master), loads in x86 and x64 |
| Trailers | [github.com/gheitmann/Trailers](https://github.com/gheitmann/Trailers) | [thread](https://forum.team-mediaportal.com/threads/new-trailers-plugin.122644) | - | 1.3.5.126, needs OnlineVideos |
| Fanart Handler | [github.com/gheitmann/FanartHandler](https://github.com/gheitmann/FanartHandler) | - | - | 4.0.5.999 |
| Latest Media Handler | [github.com/gheitmann/LatestMediaHandler](https://github.com/gheitmann/LatestMediaHandler) | - | - | 2.5.0.2026 |
| WifiRemote | [github.com/gheitmann/WifiRemote](https://github.com/gheitmann/WifiRemote) | - | - | 0.8.5.2026 |
| MyShares | [github.com/gheitmann/MyShares](https://github.com/gheitmann/MyShares) | - | - | 0.1.1.0 |
| MyMenu | [github.com/gheitmann/MyMenu](https://github.com/gheitmann/MyMenu) | - | - | 1.5.0.0 |
| MySleepTimer | [github.com/gheitmann/MySleepTimer](https://github.com/gheitmann/MySleepTimer) | [thread](https://forum.team-mediaportal.com/threads/mysleeptimer.47353) | - | 2.0.3.0 |
| Audio Switcher | [github.com/gheitmann/AudioSwitcher](https://github.com/gheitmann/AudioSwitcher) | [thread](https://forum.team-mediaportal.com/threads/audio-switcher-easily-change-audio-device-via-context-menu-using-remote-key.134209) | - | 1.1.3.5, ships its two AudioApi assemblies |
| Video Background Auto Switcher | [github.com/gheitmann/VideoBackgroundAutoSwitcher](https://github.com/gheitmann/VideoBackgroundAutoSwitcher) | - | - | 1.0.5.1 |
| OnlineVideos | [github.com/MediaPortal/mp-onlinevideos2](https://github.com/MediaPortal/mp-onlinevideos2) | - | - | 2.9.2, required by Trailers |
| World Clock | [github.com/gheitmann/WorldClock](https://github.com/gheitmann/WorldClock) | - | - | 2.0.0, clean-room rebuild |
| World News | [github.com/gheitmann/WorldNews](https://github.com/gheitmann/WorldNews) | [thread](https://forum.team-mediaportal.com/threads/worldnews-plugin-v0-9-0-for-mediaportal-1-6-0-and-higher.127765) | - | 2.1.0 |
| World Places | [github.com/gheitmann/WorldPlaces](https://github.com/gheitmann/WorldPlaces) | [thread](https://forum.team-mediaportal.com/threads/worldplaces-plugin-v0-5-0-for-mediaportal-1-6-0-and-higher.130597) | - | 2.1.5, webcam source is dead |
| Volume Control | [github.com/gheitmann/VolumeControl](https://github.com/gheitmann/VolumeControl) | - | - | 1.0.1 |
| VoiceMemo | [github.com/gheitmann/VoiceMemo](https://github.com/gheitmann/VoiceMemo) | [thread](https://forum.team-mediaportal.com/threads/voicememo-plugin-v1-0-0-for-mediaportal-1-2-0-and-higher.98560) | - | 1.0.1 |
| HTPCInfo | [github.com/gheitmann/HTPCInfo](https://github.com/gheitmann/HTPCInfo) | - | - | 2.0.9 (all 64 strings in 12 languages: 1.x templates plus completed/missing translations incl. rewritten Greek, MediaPortal gui/language selection; x64 verified en/de/fr/el) |
| Bing Image | [github.com/gheitmann/BingImage](https://github.com/gheitmann/BingImage) | [thread](https://forum.team-mediaportal.com/threads/bing-image-plugin-v0-1-6-for-mediaportal-1-6-0-and-higher.126227) | - | own port |
| MailTip | [github.com/gheitmann/MailTip](https://github.com/gheitmann/MailTip) | [thread](https://forum.team-mediaportal.com/threads/mailtip-plugin-v0-3-13-for-mediaportal-1-3-0-and-higher.123070) | - | own port |
| MediaTip | [github.com/gheitmann/MediaTip](https://github.com/gheitmann/MediaTip) | - | - | own port |
| Power Control | [github.com/gheitmann/PowerControl](https://github.com/gheitmann/PowerControl) | - | - | own port |
| Screen Control | [github.com/gheitmann/ScreenControl](https://github.com/gheitmann/ScreenControl) | - | - | own port |
| Sleep Control | [github.com/gheitmann/SleepControl](https://github.com/gheitmann/SleepControl) | - | - | own port |
| ShowTimes | [github.com/gheitmann/ShowTimes](https://github.com/gheitmann/ShowTimes) | [thread](https://forum.team-mediaportal.com/threads/showtimes-plugin-suite-v3-4-3-2017-01-09.85266) | - | own port |
| APOD | [github.com/gheitmann/APODPlugin](https://github.com/gheitmann/APODPlugin) | [thread](https://forum.team-mediaportal.com/threads/apod-astronomy-picture-of-the-day-plugin.117456) | - | own port |
| GUIWikipedia | [github.com/gheitmann/GUIWikipedia](https://github.com/gheitmann/GUIWikipedia) | - | - | own port |
| Extensions | [github.com/Mediaportal-Plugin-Team/mpei-plugin](https://github.com/Mediaportal-Plugin-Team/mpei-plugin) | - | - | MPEI 1.6.0.8 |
| LogoManager | [github.com/gheitmann/logomanager-php](https://github.com/gheitmann/logomanager-php) | [thread](https://forum.team-mediaportal.com/threads/logomanager-0-0-0-4-23-12-2013.119376) | - | own port |
| Ares | [github.com/gheitmann/Ares](https://github.com/gheitmann/Ares) | - | - | 1.4.0.999 skin+AresPlugin (fonts/textures/paths fixed), x86 and x64 verified |
| TVServerKodi | [github.com/Mediaportal-Plugin-Team/TVServerKodi](https://github.com/Mediaportal-Plugin-Team/TVServerKodi) | - | - | official v1.25.0.143 (x86/x64): verified in the real TV Server 1.39 x64: loads, starts (Start listening on port 9596), clean stop |
| Schedules Direct | [github.com/Mediaportal-Plugin-Team/mediaportal-schedulesdirect](https://github.com/Mediaportal-Plugin-Team/mediaportal-schedulesdirect) | - | - | official v1.13.0.41 / plugin 1.11.0.2: verified in the real TV Server 1.39 x64: loads, starts (creates its settings rows), clean stop; live guide download untested (no account) |
| TV-Movie EPG Import++ | [github.com/Mediaportal-Plugin-Team/TV-Movie-EPG-Import-PP](https://github.com/Mediaportal-Plugin-Team/TV-Movie-EPG-Import-PP) | - | - | official v1.7.0.84 (x86/x64, Aug 2025): verified in the real TV Server 1.39 x64: loads, starts (started all; enrichEPG 1.6.4.1), clean stop |
| Global Music Search | [github.com/Mediaportal-Plugin-Team/global-music-search](https://github.com/Mediaportal-Plugin-Team/global-music-search) | [thread](https://forum.team-mediaportal.com/threads/global-music-search-v1-8-0-2013-05-12.24057) | - | 2.1.0.12 (official release), loads in x86 and x64 |
| MultiShortcut | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MultiShortcut/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MultiShortcut/) | - | - | 2.7.0.0 (ISetupForm cast fix), x86 and x64 verified |
| InfoService | [github.com/Mediaportal-Plugin-Team/InfoService](https://github.com/Mediaportal-Plugin-Team/InfoService) | - | - | 1.9.0.81 (official release), loads in x86 and x64 |
| SubCentral | [github.com/gheitmann/SubCentral](https://github.com/gheitmann/SubCentral) | - | - | 1.2.7.999 (SubtitleDownloader 3.1.4, NLog merge), x86 and x64 verified |
| Subtitle Downloader | [github.com/gheitmann/SubtitleDownloader](https://github.com/gheitmann/SubtitleDownloader) | [thread](https://forum.team-mediaportal.com/threads/subtitledownloader.71651) | - | 3.2.0.999 (net40 AnyCPU merged DLL, upstream extension id): x64+x86 runtime test - factory lists 5 providers, TvSubtitles episode search + SaveSubtitle downloads .srt 21 KB; Subdl/OpenSubtitles 403, Podnapisi DNS dead, MovieSubtitles site error (external); MPE1 |
| World Weather Lite (SharpDX) | - | [thread](https://forum.team-mediaportal.com/threads/world-weather-lite-sharpdx-1-1-0.141119) | 0 | 1.3.4 (x64, SharpDX): loads in the 1.39 x64 client (file version 1.3.4.0, 1213 ms); its source repo epbk/MediaPortal-1-Plugins is 404, but the binary is unobfuscated (60 readable types, ILSpy-recoverable); installs HtmlAgilityPack 1.11.46 into %Base% |
| MovPicNFO | [github.com/Scrounger/movpicnfo](https://github.com/Scrounger/movpicnfo) | [thread](https://forum.team-mediaportal.com/threads/movpicnfo-v-1-0-1-1.108725) | - | 1.6.0.999 (x86, standalone tool, needs admin), build and start verified on 1.39 |
| EPG Cleaner & Schedule Repair | [github.com/gheitmann/EpgCleaner](https://github.com/gheitmann/EpgCleaner) | [thread](https://forum.team-mediaportal.com/threads/plugin-epg-cleaner-schedule-repair.133416) | S-M | 1.0.3.999 clean-room rebuild (CompatibleVersion attribute added); verified in the real TV Server 1.39 x64: loads, starts (event hook), clean stop |
| ComSkip Monitored | [github.com/erikkaashoek/Comskip](https://github.com/erikkaashoek/Comskip) | [thread](https://forum.team-mediaportal.com/threads/comskipmonitored-tvserver-plugin.107127) | S | 1.0.2.999 clean-room rebuild (baseline skips old recordings, missing-exe log throttled, CompatibleVersion); verified in the real TV Server 1.39 x64: loads, starts, clean stop |
| SkinInfo | - | - | - | 1.0.0 (official release by PBK, AnyCPU), loads in x86 and x64 |
| NetworkDriveReconnector | [github.com/gheitmann/NetworkDriveReconnector](https://github.com/gheitmann/NetworkDriveReconnector) | - | - | 0.5.999 clean-room rebuild (WNetAddConnection2, setup dialog), x86 and x64 verified |
| Update Control | [github.com/gheitmann/UpdateControl](https://github.com/gheitmann/UpdateControl) | - | - | 1.9.1.999 clean-room rebuild (Windows Update Agent query, skin properties), x86 and x64 verified |
| MyPrograms | [github.com/gheitmann/MyPrograms](https://github.com/gheitmann/MyPrograms) | - | - | 1.0.1.999 (port of 1.0.1.0; Common.GUIPlugins, SharpDX), x86 and x64 verified |
| Intelligent Frame Correction | [github.com/Marvman/intelligent-frame-correction](https://github.com/Marvman/intelligent-frame-correction) | - | - | 2.0.4.999 (DirectX-using entfernt, AnyCPU), x86 and x64 verified |
| World Weather | [github.com/gheitmann/WorldWeather](https://github.com/gheitmann/WorldWeather) | - | S-M | clean-room successor World Weather (SharpDX) 1.3.1.999 (Open-Meteo default, optional OpenWeatherMap with own API key; window 7977; forecast incl. hourly trend icons, images, feeds, astronomy, calendar, 5-year history incl. hourly pressure/humidity, charts dark/light, en/de); x86/x64 verified |
| mpNZB | [github.com/Shukuyen/mpNZB](https://github.com/Shukuyen/mpNZB) | - | - | 1.5.5.999 (AnyCPU build, destinations fixed), x86 and x64 verified; bundled sites are from 2013 |
| TVWishList | [github.com/huha001/TvWishList](https://github.com/huha001/TvWishList) | - | M | 1.4.6.999: client loads in x86/x64; TV Server DLL verified in the real TV Server 1.39 x64; fixed stop hang (pipe Connect(500), AnyCPU) |
| TsBufferExtractor | [github.com/regeszter/TsBufferExtractor](https://github.com/regeszter/TsBufferExtractor) | [thread](https://forum.team-mediaportal.com/threads/tsbufferextractor-plugin-for-tvserver.125776) | M | 0.6.2.999: verified in the real TV Server 1.39 x64: loads, starts, HTTP channel port 9998 open, clean stop |
| MPCleaner | [github.com/m3rcury/MPCleaner](https://github.com/m3rcury/MPCleaner) | [thread](https://forum.team-mediaportal.com/threads/mpcleaner-plugin-to-delete-images-from-your-thumbs-folder-that-are-no-longer-in-use.108953) | - | 1.1.1 (port of 1.1.0.16, SQLite 1.0.117 refs), x86 and x64 verified |
| RadioTime | [github.com/gheitmann/RadioTime](https://github.com/gheitmann/RadioTime) | - | - | 0.7.0.999 (port of 0.7.0.0, CompatibleVersion, BASS ns), x86 and x64 verified |
| My Films | [github.com/GuzziMP/my-films](https://github.com/GuzziMP/my-films) | - | L | 6.1.2.999 (NLog 1.0, MediaInfoWrapper, WScript.Shell late binding), x86 and x64 verified |
| Clickfinder ProgramGuide | [github.com/gheitmann/ClickfinderProgramGuide](https://github.com/gheitmann/ClickfinderProgramGuide) | [thread](https://forum.team-mediaportal.com/threads/clickfinder-programguide-1-0-0-0-beta.108586/#post-872542) | - | 1.6.4.999 (AnyCPU VB port of 1.6.4.0; old Jet code was dead upstream, no native 32-bit dependency; x64/x86 client load verified; needs TV Movie EPG Import++ data (TvMovieProgram table) for guide entries; MPE1, optional legacy skins) |
| AtmoLight | [github.com/gheitmann/AtmoLight](https://github.com/gheitmann/AtmoLight) | [thread](https://forum.team-mediaportal.com/threads/atmolight-1-15-1-0-2015-01-12.125633) | - | 1.18.6.999 AnyCPU + Core 3.0.1.0: SharpDX.Direct3D9 frame capture replaces Managed DirectX/SlimDX and native AtmoDXUtil.dll; x64+x86 client loads and starts (AtmoLight 1.18.6.999, Core 3.0.1.0, API receiver started); capture path needs playback/LED target; MPE1 |

## 3. Builds against 1.39, runtime test still open

| Plugin | Source | Support | Effort | Note |
|---|---|---|---|---|

## 4. No port needed

| Plugin | Source | Support | Effort | Note |
|---|---|---|---|---|
| PowerScheduler++ | [github.com/MediaPortal/MediaPortal-1](https://github.com/MediaPortal/MediaPortal-1) | - | 0 | part of the MediaPortal core since 1.5 |
| World Weather Lite | - | [thread](https://forum.team-mediaportal.com/threads/worldweather-lite.115486) | 0 | ships with the 1.39 x64 setup (AnyCPU) |
| HTPCInfo Gauge Image Creator | [github.com/gheitmann/HTPCInfo](https://github.com/gheitmann/HTPCInfo) | [thread](https://forum.team-mediaportal.com/threads/htpcinfo-plugin-v1-11-3-for-mediaportal-1-3-0-and-higher.68791) | 0 | standalone EXE, no MediaPortal binding |
| MPTagThat | [github.com/MediaPortal/MPTagThat-2](https://github.com/MediaPortal/MPTagThat-2) | - | 0 | standalone tool, not an MP plugin |
| HTPCInfo TVServer Monitor | [github.com/gheitmann/HTPCInfo](https://github.com/gheitmann/HTPCInfo) | - | 0 | its job is done by HTPCInfo 2.x |
| aMPdroid | [code.google.com/archive/p/a-mp-droid/](https://code.google.com/archive/p/a-mp-droid/) | - | 0 | external Android client (WifiRemote/GMA); not an MP plugin |
| iPiMP | [code.google.com/archive/p/ipimp/](https://code.google.com/archive/p/ipimp/) | - | 0 | external ASP.NET web interface (IIS); not an MP1 plugin |
| MPCoreChanger | [github.com/ambilight-4-mediaportal/MPCoreChanger](https://github.com/ambilight-4-mediaportal/MPCoreChanger) | - | 0 | obsolete: Core.dll changes included since MP 1.6 |
| EasyMote | - | [thread](https://forum.team-mediaportal.com/threads/easymote-plug-in.107102) | 0 | external Android remote app; easymote.com gone; not an MP plugin |
| HECo - Home Entertainment Control | - | [thread](https://forum.team-mediaportal.com/threads/heco-home-entertainment-control-app.126818) | 0 | external client app (hecp-app.com); not an MP plugin |
| MPTvScheduler for Android | - | [thread](https://forum.team-mediaportal.com/threads/mpextended-mobil-access-for-mp2-only-for-tv-access.137797) | 0 | external Android client app (MPExtended); not an MP plugin |
| TvPortal for AppleTV | - | [thread](https://forum.team-mediaportal.com/threads/tvportal-appletv-tv-frontend.134847) | 0 | external tvOS client app (MPExtended); not an MP plugin |
| TvPortal for iOS | - | - | 0 | external iOS client app (MPExtended); not an MP plugin |
| xpTunes | - | - | 0 | Windows Sidebar gadget; not an MP plugin |

## 5. Portable with small effort (S, up to 2 person-days)

| Plugin | Source | Support | Effort | Note |
|---|---|---|---|---|
| Android Remote | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/AndroidRemote/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/AndroidRemote/) | - | S | SVN AndroidRemote; web-server remote; retarget + MPE1 |
| Connect 4 | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Connect4/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Connect4/) | - | S | SVN Connect4; simple game; retarget + MPE1 |
| FRITZ!Box Manager | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/FritzBox/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/FritzBox/) | [thread](https://forum.team-mediaportal.com/threads/fritz-box-manager-deutsches-forum.103178) | S | SVN FritzBox; FRITZ!Box call/info integration |
| Frustration | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Frustration/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Frustration/) | - | S | SVN Frustration; simple game; retarget + MPE1 |
| Hexxagon | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyHexxagon/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyHexxagon/) | - | S | SVN MyHexxagon; simple game; retarget + MPE1 |
| ListeningTo | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/ListeningTo/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/ListeningTo/) | - | S | SVN ListeningTo; listening-status integration |
| Message Plugin | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MessagePlugin/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MessagePlugin/) | [thread](https://forum.team-mediaportal.com/threads/message-plugin.120102) | S | SVN MessagePlugin; old messaging plugin |
| MicasaVerde Vera Controller | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/VeraControl/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/VeraControl/) | - | S | SVN VeraControl; Vera HTTP scene control |
| MusicBrainzRating | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MusicBrainzRating/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MusicBrainzRating/) | - | S | SVN MusicBrainzRating; rating submit |
| Music Rating Updater | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MusicRatingUpdater/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MusicRatingUpdater/) | - | S | SVN MusicRatingUpdater; writes ratings to tags |
| MyAlarm | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyAlarm/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyAlarm/) | - | S | SVN MyAlarm; local alarm/reminder |
| My Emulators | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyEmulators/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyEmulators/) | - | S | SVN MyEmulators; external emulator launcher |
| My MPlayer | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyMPlayer/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyMPlayer/) | - | S | SVN MyMPlayer; external MPlayer window |
| MyPipes | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyPipes/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyPipes/) | - | S | SVN MyPipes; puzzle game; retarget + MPE1 |
| MySports | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Sport/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Sport/) | [thread](https://forum.team-mediaportal.com/threads/mysports-plugin.131737) | S | SVN Sport; TheSportsDB.com API |
| MyVolume | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyVolume/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyVolume/) | - | S | SVN MyVolume; per-channel volume values |
| One Button Music | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/OneButtonMusic/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/OneButtonMusic/) | - | S | SVN OneButtonMusic; play-key handling |
| ShortCut'er | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/ShortCuter&amp;SkinEditor/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/ShortCuter&amp;SkinEditor/) | [thread](https://forum.team-mediaportal.com/threads/shortcuter-plugin-v2.121721) | S | SVN ShortCuter&SkinEditor; keyboard shortcuts |
| W7 Caller ID | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/CallerId/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/CallerId/) | - | S | SVN CallerId; W7 Caller ID client |
| WiFiManager | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/WiFiManager/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/WiFiManager/) | - | S | SVN WiFiManager; WLAN connect UI |
| YAC Listener Caller-ID | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/CallerId/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/CallerId/) | [thread](https://forum.team-mediaportal.com/threads/yac-listener-caller-id.124247) | S | SVN CallerId; YAC caller ID client |
| Yahtzee | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Yahtzee/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Yahtzee/) | - | S | SVN Yahtzee; dice game; retarget + MPE1 |
| Axis Cameras | [code.google.com/archive/p/axis-camera-mpplugin/](https://code.google.com/archive/p/axis-camera-mpplugin/) | - | S | Google Code source archive; camera stream viewer |
| Hebrew Subtitle Downloader | [code.google.com/archive/p/hebrewsubtitledownloader/](https://code.google.com/archive/p/hebrewsubtitledownloader/) | - | S | Google Code source archive; SubtitleDownloader provider |
| mp-transmission | [github.com/bushbrother/mp-transmission](https://github.com/bushbrother/mp-transmission) | [thread](https://forum.team-mediaportal.com/threads/release-mp-transmission-a-transmission-torrent-plugin.103772) | S | github.com/bushbrother/mp-transmission; Transmission RPC |
| MusicInfoHandler | [code.google.com/archive/p/musicinfohandler/](https://code.google.com/archive/p/musicinfohandler/) | [thread](https://forum.team-mediaportal.com/threads/musicinfo-handler.127760) | S | Google Code source archive; background metadata scraper |
| MyTorrents | [github.com/Mediaportal-Plugin-Team/mp-mytorrents](https://github.com/Mediaportal-Plugin-Team/mp-mytorrents) | [thread](https://forum.team-mediaportal.com/threads/mytorrents-0-70-stable-updated-13-10-2012.56482) | S | Mediaportal-Plugin-Team/mp-mytorrents updated for 1.39 x64 |
| my TvNiveauChecker | [code.google.com/archive/p/mytvniveauchecker/](https://code.google.com/archive/p/mytvniveauchecker/) | [thread](https://forum.team-mediaportal.com/threads/my-tvniveauchecker.123244) | S | Google Code source archive; blocks configured TV programs |
| NotificationBar | [code.google.com/archive/p/mpnotificationbar/](https://code.google.com/archive/p/mpnotificationbar/) | - | S | Google Code source archive; global notification bar |
| BackupSettings | [github.com/Mediaportal-Plugin-Team/BackupSettings](https://github.com/Mediaportal-Plugin-Team/BackupSettings) | - | S | Mediaportal-Plugin-Team/BackupSettings AnyCPU (v1.3.0.29, 2025) |
| DVDArt Plugin | [github.com/Mediaportal-Plugin-Team/DVDArt](https://github.com/Mediaportal-Plugin-Team/DVDArt) | [thread](https://forum.team-mediaportal.com/threads/dvdart-plugin-that-scrapes-fanart-tv-for-dvd-cover-art-of-you-movie-collection-in-movingpictures.112847) | S | Mediaportal-Plugin-Team/DVDArt AnyCPU (v1.0.5.108, 2024) |
| MPSync | [github.com/Mediaportal-Plugin-Team/MPSync](https://github.com/Mediaportal-Plugin-Team/MPSync) | [thread](https://forum.team-mediaportal.com/threads/plugin-mpsync-mediaportal-synchronization.117417/#post-975411) | S | Mediaportal-Plugin-Team/MPSync AnyCPU (v1.0.5.124, 2024) |
| Spectrum Analyzer | [github.com/andrewjswan/mediaportal.spectrum.analyzer](https://github.com/andrewjswan/mediaportal.spectrum.analyzer) | - | S | andrewjswan/mediaportal.spectrum.analyzer AnyCPU (v2.0.0.22) |
| MyVideo Importer | [github.com/andrewjswan/mediaportal-myvideo-importer](https://github.com/andrewjswan/mediaportal-myvideo-importer) | - | S | andrewjswan/mediaportal-myvideo-importer AnyCPU (v1.0.1.19) |
| WatchedSynchronizer | [github.com/antihero05/WatchedSynchronizer](https://github.com/antihero05/WatchedSynchronizer) | [thread](https://forum.team-mediaportal.com/threads/plugin-watchedsyn.129230) | S | github.com/antihero05/WatchedSynchronizer; deprecated upstream |

## 6. Portable with medium effort (M, 3 to 10 person-days)

| Plugin | Source | Support | Effort | Note |
|---|---|---|---|---|
| Canadian Weather Using Environment Canada Content | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/CanadianWeather/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/CanadianWeather/) | - | M | SVN CanadianWeather; Environment Canada feed URLs to check |
| CentralizedDatabase | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/CentralizedDatabase/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/CentralizedDatabase/) | [thread](https://forum.team-mediaportal.com/threads/centralizeddatabase.129630) | M | SVN CentralizedDatabase; multi-HTPC DB/folder sync |
| My Emulators 2 | [github.com/brownard/MyEmulators2](https://github.com/brownard/MyEmulators2) | - | M | SVN MyEmulators + github.com/brownard/MyEmulators2; rework |
| Shoutcast Directory | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/ShoutcastDirectory/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/ShoutcastDirectory/) | - | M | SVN ShoutcastDirectory; directory API to update |
| Download central | [code.google.com/archive/p/dlcentral/](https://code.google.com/archive/p/dlcentral/) | - | M | Google Code source archive; download-manager integration |
| MyScoreCenter | [code.google.com/archive/p/scorecenter/](https://code.google.com/archive/p/scorecenter/) | - | M | Google Code source archive; configurable web scraping |
| PureAudio Music Player | [code.google.com/archive/p/pureaudio-mediaportal-plugin/](https://code.google.com/archive/p/pureaudio-mediaportal-plugin/) | - | M | Google Code source archive; external WASAPI player |
| Translator | [code.google.com/archive/p/mp-translator/](https://code.google.com/archive/p/mp-translator/) | - | M | Google Code source archive; web translation endpoints to review |
| AirPlayer | [github.com/brownard/ShairportSharp](https://github.com/brownard/ShairportSharp) | [thread](https://forum.team-mediaportal.com/threads/airplayer-airport-express-speaker-emulator.124789) | M | github.com/brownard/ShairportSharp; AirPlay server + MP plugin |

## 7. Not rescuable — separate list

### 7.1 No source code exists

| Plugin | Source | Support | Note |
|---|---|---|---|
| TVAnytime | no repository | [thread](https://forum.team-mediaportal.com/threads/plugin-tvanytime.117439) | no source, x86 SQLite plus IMDb scraping |
| WTV Organizer | no repository | - | no source, TheTVDB v1 gone |
| Media Slayer | no repository | - | no source, encoder orchestration |
| World Weather (original) | no repository | - | binary only, no repository anywhere |
| MediaPortal Url Source Splitter | [github.com/Mediaportal-Plugin-Team/MPUrlSourceSplitter](https://github.com/Mediaportal-Plugin-Team/MPUrlSourceSplitter) | - | no source in MPUrlSourceSplitter repo; DirectShow filter |
| MediaPortal IPTV filter and url source splitter | [github.com/Mediaportal-Plugin-Team/MPUrlSourceSplitter](https://github.com/Mediaportal-Plugin-Team/MPUrlSourceSplitter) | [thread](https://forum.team-mediaportal.com/threads/merging-mediaportal-url-source-splitter-iptv-filter.121165) | MPUrlSourceSplitter repo has README/LICENSE only; DirectShow filter |
| MP3D | no repository | [thread](https://forum.team-mediaportal.com/threads/beta-update-2011-10-15-mp3d-render-3d-videos-via-mediaportal.85727) | Codeplex project gone; source not published elsewhere |
| EmailScheduler | no repository | - | development stopped; no public source found |
| EndlessCheez | no repository | - | MP 1.2 beta game; no source |
| MyChitChat | no repository | - | MP 1.2 beta plugin; no source |
| GuiControlsDemo | no repository | - | demo plugin for controls; no source |
| MuSh-Stopper | no repository | - | marked no longer available; no source |
| Asterisk Caller ID Lookup | no repository | [thread](https://forum.team-mediaportal.com/threads/new-plugin-asterisk-caller-id-notify-acid-notify.109939) | Asterisk AMI listener; no source |
| ARC - Audio Renderer Changer | no repository | - | Windows audio endpoint switching; no source |
| Bluray Handler 0.9.7 | no repository | - | player-factory wrapper; no source |
| DirecTV SHEF IP Control | no repository | - | DirecTV SHEF IP control; no source |
| EventGhostPlus | no repository | [thread](https://forum.team-mediaportal.com/threads/eventghostplus.113463) | EventGhost integration; no public source found |
| eventTrigger | no repository | - | htpcsolutions.com gone; no source |
| File Explorer | no repository | [thread](https://forum.team-mediaportal.com/threads/file-explorer.72076) | file manager plugin; no source found |
| HNBTecaj | no repository | - | Croatian National Bank rates; no source |
| iSpy | no repository | - | legacy iSpy endpoint; no source |
| meteo.hr | no repository | - | meteo.hr scrape; no source |
| MPDomoticz | no repository | [thread](https://forum.team-mediaportal.com/threads/mpdomoticz-a-plugin-for-domoticz.126633) | Domoticz API; no source |
| MP ONLINE MIXES | no repository | [thread](https://forum.team-mediaportal.com/threads/new-plugin-mp-online-mixes.108988) | SoundCloud mix search; no source |
| MP Photo Slideshow | no repository | [thread](https://forum.team-mediaportal.com/threads/plugin-alpha-mp-photo-slideshow.121708) | template slideshow plugin; no source |
| MPSeries mover | no repository | [thread](https://forum.team-mediaportal.com/threads/mpseries-mover.137484) | series file mover utility; no source |
| MPStreamRipper | no repository | - | external streamripper frontend; no source |
| MP Upnp Renderer | no repository | - | UPnP renderer plugin; no source |
| MyWebradio | no repository | [thread](https://forum.team-mediaportal.com/threads/webradio-plugin-ohne-tv-test-hilfe-gesucht.118441) | bundled station list plugin; no source |
| Recordings Copier and Deleter | no repository | - | TV Server copy/delete automation; no source |
| Satellite Manager | no repository | - | satellite tuning web scrape; no source |
| Smart Playlists | no repository | - | smart playlist plugin; no source |
| Streamradio | no repository | - | BASS streaming radio plugin; no source |
| TEMPer | no repository | - | USB TEMPer sensor plugin; no source |
| RAW Picture Viewer | no repository | [thread](https://forum.team-mediaportal.com/threads/raw-viewer-plugin-for-mediaportal-1-2-0.106245) | RAW codec viewer; no source |
| Web Radio Importer | no repository | - | TV Server stream import plugin; no source |
| WOL-PowerManager | no repository | - | Wake-on-LAN automation; no source |
| Essential | no repository | - | skin for discontinued MPDisplay++ host; mpdisplay2.de dead |
| Essential Widescreen | no repository | - | skin for discontinued MPDisplay++ host; mpdisplay2.de dead |
| MPDisplay++ - Avallanche Skin (WideScreen) | no repository | - | skin for discontinued MPDisplay++ host; mpdisplay2.de dead |
| MPDisplay++ - Avallanche Skin | no repository | - | skin for discontinued MPDisplay++ host; mpdisplay2.de dead |
| MPDisplay++ - Avalon Skin (Widescreen) | no repository | - | skin for discontinued MPDisplay++ host; mpdisplay2.de dead |
| MPDisplay++ - Avalon Skin | no repository | - | skin for discontinued MPDisplay++ host; mpdisplay2.de dead |
| MPDisplay++ - Extended Display/Touchscreen Plugin | no repository | [thread](https://forum.team-mediaportal.com/threads/mpdisplay-v0-9-5-0.123027) | MPDisplay++ host discontinued; mpdisplay2.de dead; no source |
| MPDisplay++ - Streamed Skin (Widescreen) | no repository | - | skin for discontinued MPDisplay++ host; mpdisplay2.de dead |
| MPDisplay++ - StreamedMP Skin | no repository | - | skin for discontinued MPDisplay++ host; mpdisplay2.de dead |

### 7.2 The external service is gone

| Plugin | Source | Support | Note |
|---|---|---|---|
| BrowseTheWeb | [github.com/Mediaportal-Plugin-Team/BrowseTheWeb](https://github.com/Mediaportal-Plugin-Team/BrowseTheWeb) | [thread](https://forum.team-mediaportal.com/threads/browse-the-web-webbrowser.107285) | GeckoFX 45 is 32-bit only |
| MyVideoRedo | [github.com/bpohvoodoo/MPVideoRedo5](https://github.com/bpohvoodoo/MPVideoRedo5) | - | VideoReDo discontinued |
| My Anime 3 | [github.com/ShokoAnime/MyAnime3](https://github.com/ShokoAnime/MyAnime3) | [thread](https://forum.team-mediaportal.com/threads/my-anime-3.107475) | repository archived, Shoko and TVDB v1 |
| OnDemand | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/OnDemand/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/OnDemand/) | - | requires Silverlight; UK catch-up DRM; SVN source |
| Online photos&friends | [code.google.com/archive/p/social-plugin/](https://code.google.com/archive/p/social-plugin/) | - | Hi5/PicasaWeb/Facebook/Flickr endpoints retired; SVN source |
| Flash Games | [code.google.com/archive/p/mp-flashgames/](https://code.google.com/archive/p/mp-flashgames/) | [thread](https://forum.team-mediaportal.com/threads/new-plugin-flash-games-1-0-0-3.125115) | Adobe Flash and Unity Web Player discontinued |
| HeadWeb | [github.com/pilehave/headweb-mp](https://github.com/pilehave/headweb-mp) | - | HeadWeb rental store closed; source pilehave/headweb-mp |
| Pandora MusicBox | [code.google.com/archive/p/pandora-musicbox/](https://code.google.com/archive/p/pandora-musicbox/) | - | Pandora unofficial API/geo restrictions; Google Code source |
| Youtube.Fm | [code.google.com/archive/p/youtube-fm-for-mediaportal/](https://code.google.com/archive/p/youtube-fm-for-mediaportal/) | - | YouTube Data API v2 retired; Google Code archive + GitHub mirrors |
| Netflix Wrapper | [github.com/sytone/MediaPortalNetflixWrapper](https://github.com/sytone/MediaPortalNetflixWrapper) | [thread](https://forum.team-mediaportal.com/threads/new-plugin-netflix-wrapper.125254) | Netflix HTML/DRM path gone; sytone/MediaPortalNetflixWrapper |
| BBC Weather | no repository | - | BBC weather data feeds retired; no source |
| Google Calendars | no repository | - | Google Calendar GData API retired; no source |
| Mein Kinoprgramm | no repository | - | listing states non-functional; cinema data source gone |
| My Netflix | no repository | - | Netflix instant-view API/DRM retired; no source |
| NetflixAlpha | no repository | [thread](https://forum.team-mediaportal.com/threads/netflix-plugin-netflixalpha.119145) | Netflix API closed; project site gone |
| MyPlexMedia | no repository | - | legacy Plex plugin API retired; no source |
| museMote Server for iPad | no repository | - | iPad remote app discontinued; vendor site gone; no source |
| Opera Mobile Launcher (Web Browser) | no repository | - | Opera Mobile Emulator discontinued; no source |
| Videoload Plugin (German only) | no repository | - | Videoload store closed; no source |
| yrWeather | no repository | [thread](https://forum.team-mediaportal.com/threads/yrweather-plugin-1-0-2-0.85925) | legacy yr.no place feed retired; no source |
| My Anime 2 | no repository | - | superseded by My Anime 3 (blocked: Shoko/TVDB v1); no source |
| TV Server Thumbnailer Script | no repository | [thread](https://forum.team-mediaportal.com/threads/tv-thumbnailer-custom-rec-tv-thumbs-better-h264-support.113415) | TheTVDB v1 retired; script only; no source |
| Stocks & Indices (deprecated) | no repository | - | deprecated; finance data feeds retired; no source |

### 7.3 Blocked by 32-bit native code

| Plugin | Source | Support | Note |
|---|---|---|---|
| Burner | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Burner/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Burner/) | - | madlldlib, MediaInfo and Cygwin DLLs in-process |
| mvCentral | [github.com/trevornicholls/mvcentral](https://github.com/trevornicholls/mvcentral) | - | ships an x86 MediaInfo |
| CECRemote | [github.com/tuomas-k/CECRemote](https://github.com/tuomas-k/CECRemote) | [thread](https://forum.team-mediaportal.com/threads/cecremote-control-mediaportal-using-your-tvs-remote.114029) | libcec and LibCecSharp x86 |

## 8. Recommendations for skin updates

**Playbook for the next skins:** [SKIN-PORT-PLAN.md](SKIN-PORT-PLAN.md) - phase model, tooling, the community tag list and the measured per-skin effort.

Before a skin is ported again, its forum category has to be checked - the repository entry is often older than what the community uses. Findings from this pass:

| Skin | What the forum has | Recommendation |
|---|---|---|
| aMPed | [aMPed HD (1920x1080)](https://forum.team-mediaportal.com/threads/amped-hd-1920-x-1080-based-on-amped-v3-6-3-2060.132480/) - a 1080p variant on the same 3.6.3.2060 base, thread active until February 2018; [Fixes for Amped](https://forum.team-mediaportal.com/threads/fixes-for-amped.138246/) updated April 2025 | **done in 4.1.0**: the HD layout is merged value by value (11,193 geometry values, 0 deviations), artwork stays ours; Fixes-for-Amped thread reviewed 15 Dec 2026: no patches/attachments posted, the 2018 Radio Guide/include findings are fixed in 4.1.0.0, the April 2025 MyFilms fanart question is unresolved upstream |
| StreamedMP | active thread *StreamedMP MP x64 support* (October 2025): the standalone EXE installer refuses MP x64, manual copy works but the mediastream font must be copied to %Fonts%; source is github.com/damienhaynes/streamedmp (master 2026-05-17, release 3.2.2.0 2020), the repository entry is 3.2.1.0 from 2017 | **done in 3.2.3**: upstream master (2026-05-17) ported; four undefined fonts and missing core textures repaired, one oversized fanart scaled; old plugin DLLs dropped (skin runs without any plugin, verified with all third-party plugins disabled); worksheet: STREAMEDMP-WORKSHEET.md |
| MayaHD | thread activity November 2024 on 1.6.0.0 | check whether the 2024 posts contain patches newer than 1.7.0.0 before re-porting |
| LCARS | author asked that his skins are not forked (December 2026); his 11.5 from November 2023 is already 1920x1080 and loads on 1.39 | use catavolt's own release; the withdrawn port is not linked or distributed here |
| PureVisionHD | 12.6 released 28 November 2026, the most recently updated skin in the repository | if we support it, start from 12.6, never from the 2012 branch entries |
| Xtreme | 1.9.0.0 from July 2025 in repository and thread | current, a candidate for the next port |

General rule: the *newest in forum* column is the earlier warning system. A skin with an old repository entry can still be alive - LCARS (2023), Ares (2023), Titan Extended (2024) and Xtreme (2025) were all wrongly filed as dead in the first version of this list.

## 9. Summary

| Category | Count |
|---|---|
| Skins ported by this project | 11 |
| Skins shipped with MediaPortal 1.39 | 1 |
| Other skins in the repository | 30 |
| Plugins running on 1.39 | 59 |
| Plugins building, test open | 0 |
| Plugins needing no port | 14 |
| Portable, S | 35 |
| Portable, M | 9 |
| Blocked (no source, dead service, native code) | 72 |

## 10. How this page is produced

Generated from `entries.csv` (one row per repository entry: version, last update, author, thread, download link), `skindata.csv` (forum category and its newest thread per skin) and the assessment table in `gen_page2.py`. Regenerating keeps the wiki and the GitHub copy in sync.
