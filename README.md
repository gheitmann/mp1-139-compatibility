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

Dates are ISO `YYYY-MM-DD`. **Last change** is the latest dated change of the row (the 1.39 release for `1.39 (c)` rows, otherwise the repository entry or source repository; GitHub release/commit dates re-read on 15 December 2026). **Last change before 1.39** is the repository entry version and date that was current before this project's 1.39 version; `-` when the row has no new 1.39 version. Tables are sorted by **Last change**, newest first.

## 1. Skins — all 42 entries of the repository

| Skin | 1.39 compatibility | Version | Last change | Last change before 1.39 | Author | Source | Support | Newest in forum |
|---|---|---|---|---|---|---|---|---|
| Ares | 1.39 (c) | 1.4.0.999 | 2026-12-15 | 1.0.11.0, 2023-05-16 | wizard123 | [github.com/gheitmann/Ares](https://github.com/gheitmann/Ares) | [forum](https://forum.team-mediaportal.com/forums/ares-skin-feedback.716/) | - |
| Mustayaluca | 1.39 (c) | 0.6.3.0 | 2026-12-15 | 0.6.2.0, 2014-01-12 | dlarge500 | [github.com/gheitmann/Mustayaluca](https://github.com/gheitmann/Mustayaluca) | [forum](https://forum.team-mediaportal.com/forums/mustayaluca.665/) | 2021-08-24 Mustayaluca 0.6.2.0 Final (12/01/2014 MP ... |
| aMPed | 1.39 (c) | 4.1.0 (1080p) | 2026-12-14 | 3.6.3, 2015-01-03 | CyberSimian | [github.com/gheitmann/aMPed](https://github.com/gheitmann/aMPed) | [forum](https://forum.team-mediaportal.com/forums/amped.495/) | 2025-04-06 Fixes for Amped |
| Avallanche | 1.39 (c) | 1.6.1.0 | 2026-12-14 | 1.6.0.9, 2014-11-02 | sweborn | [github.com/gheitmann/Avallanche](https://github.com/gheitmann/Avallanche) | [thread](https://forum.team-mediaportal.com/threads/avallanche-a-skin-based-on-avalon.119852) | 2023-01-01 AvallancheAddict (an Avallanche Theme) - ... |
| Avalon Skin | 1.39 (c) | 1.5.3.0 | 2026-12-14 | 1.5.2.0, 2015-01-01 | dlarge500 | [github.com/gheitmann/Avalon](https://github.com/gheitmann/Avalon) | [forum](https://forum.team-mediaportal.com/forums/avalon.553/) | 2019-01-28 Avalon 1.5.2.0 ***01-01-15*** for MP 1.10.0 |
| StreamedMP | 1.39 (c) | 3.2.3 | 2026-12-14 | 3.2.1.0, 2017-11-04 | ltfearme | [github.com/gheitmann/StreamedMP](https://github.com/gheitmann/StreamedMP) | [forum](https://forum.team-mediaportal.com/forums/streamedmp.301/) | 2025-10-23 StreamedMP MP x64 support |
| Titan Extended | 1.39 (c) | 5.0.1.6 | 2026-12-14 | 5.0.1.5, 2024-03-26 | ncoH | [github.com/gheitmann/TitanExtended](https://github.com/gheitmann/TitanExtended) | [forum](https://forum.team-mediaportal.com/forums/titan-skin-feedback.644/) | - |
| Xtreme | 1.39 (c) | 1.9.1 | 2026-12-14 | 1.9.0.0, 2025-07-07 | marduk65 | [github.com/gheitmann/Xtreme](https://github.com/gheitmann/Xtreme) | [thread](https://forum.team-mediaportal.com/threads/themes-mods-addons-for-skin-xtreme.112445) | 2025-07-07 Skin Xtreme (Widescreen 16:9) **** 07/07/... |
| Apollo | 1.39 (c) | 1.2.0 | 2026-12-12 | 1.1.0.0, 2016-03-15 | wizard123 | [github.com/gheitmann/Apollo](https://github.com/gheitmann/Apollo) | [thread](https://forum.team-mediaportal.com/threads/apollo-for-mediaportal-1.130802) | 2022-11-30 Mods |
| MayaHD | 1.39 (c) | 1.8.0.0 | 2026-12-12 | 2014-10-09 | dlarge500 | [github.com/gheitmann/MayaHD](https://github.com/gheitmann/MayaHD) | [thread](https://forum.team-mediaportal.com/threads/mayahd-1-2-0-0-final-17-07-2012-for-mp-1-2-x.109472/#post-883456) | 2024-11-14 MayaHD 1.6.0.0 stable ***09.10.2014*** fo... |
| TITANIUS | 1.39 (c) | 1.8.0.x | 2026-12-11 | 1.7.0.0, 2015-07-18 | powermarcel10 | [github.com/gheitmann/Titanius](https://github.com/gheitmann/Titanius) | [forum](https://forum.team-mediaportal.com/forums/titanius.674/) | 2018-04-07 Homescreen tile labels are offset |
| PureVisionHD 1080 | not tested | 12.6 | 2026-11-28 | - | catavolt | [github.com/Mediaportal-Plugin-Team/PureVisionHD](https://github.com/Mediaportal-Plugin-Team/PureVisionHD) | [thread](https://forum.team-mediaportal.com/threads/purevisionhd-16-9.28714) | 2026-11-28 PureVisionHD 1080 |
| PureVisionHD Xmas Edition | not tested | 12.6 | 2026-11-28 | - | catavolt | [github.com/Mediaportal-Plugin-Team/PureVisionHD](https://github.com/Mediaportal-Plugin-Team/PureVisionHD) | [thread](https://forum.team-mediaportal.com/threads/purevisionhd-1080.28714) | 2026-11-28 PureVisionHD 1080 |
| DefaultWide HD | core | 1.4 | 2026-07-18 | - | catavolt | [github.com/Mediaportal-Plugin-Team/DefaultWideHD](https://github.com/Mediaportal-Plugin-Team/DefaultWideHD) | [thread](https://forum.team-mediaportal.com/threads/defaultwide-hd.128001) | - |
| LCARS | author maintained | 11.5 | 2023-11-18 | - | catavolt | - | [thread](https://forum.team-mediaportal.com/threads/lcars-wide-16-9.33815) | - |
| Xtreme eXtension Pack | not tested | 1.3.0.0 | 2018-04-10 | - | marduk65 | [github.com/gheitmann/Xtreme](https://github.com/gheitmann/Xtreme) | [forum](https://forum.team-mediaportal.com/forums/xtreme.687/) | 2025-07-07 Skin Xtreme (Widescreen 16:9) **** 07/07/... |
| StreamedMP MOD | not tested | 3.1.0.3495 | 2016-02-29 | - | m3rcury | [github.com/gheitmann/StreamedMP](https://github.com/gheitmann/StreamedMP) | [thread](https://forum.team-mediaportal.com/threads/mod-movingpictures-tvseries-layouts.86305) | 2025-10-23 StreamedMP MP x64 support |
| Athena | not tested | 1.1.0.0 | 2014-06-03 | - | wizard123 | - | [forum](https://forum.team-mediaportal.com/forums/athena.672/) | 2015-05-13 General Talk |
| Frames | not tested | 1.4.2 | 2013-11-17 | - | Lbr_Lion | - | [forum](https://forum.team-mediaportal.com/forums/frames.640/) | 2021-03-05 Frames for MediaPortal 1.4.0 and higher |
| StreamedMP HD Theme | not tested | - | 2013-03-24 | - | m3rcury | [github.com/gheitmann/StreamedMP](https://github.com/gheitmann/StreamedMP) | [thread](https://forum.team-mediaportal.com/threads/theme-streamedmp-hd.114964) | 2025-10-23 StreamedMP MP x64 support |
| PureVisionHD | not tested | 5.2 | 2012-07-10 | - | catavolt | [github.com/Mediaportal-Plugin-Team/PureVisionHD](https://github.com/Mediaportal-Plugin-Team/PureVisionHD) | [forum](https://forum.team-mediaportal.com/forums/purevision.258/) | 2026-11-28 PureVisionHD 1080 |
| Reflex Skin | not tested | 0.0.0.161 | 2012-06-17 | - | pilehave | - | [thread](https://forum.team-mediaportal.com/threads/skin-preview-reflex.107951) | - |
| PureVisionHD Horizon | not tested | 5.2 | 2012-03-18 | - | catavolt | [github.com/Mediaportal-Plugin-Team/PureVisionHD](https://github.com/Mediaportal-Plugin-Team/PureVisionHD) | [forum](https://forum.team-mediaportal.com/forums/purevision.258/) | 2026-11-28 PureVisionHD 1080 |
| PureVisionHD Metro | not tested | 5.1.1 | 2012-01-25 | - | catavolt | [github.com/Mediaportal-Plugin-Team/PureVisionHD](https://github.com/Mediaportal-Plugin-Team/PureVisionHD) | [forum](https://forum.team-mediaportal.com/forums/purevision.258/) | 2026-11-28 PureVisionHD 1080 |
| PureVision | not tested | 5.1 | 2012-01-24 | - | catavolt | [github.com/Mediaportal-Plugin-Team/PureVisionHD](https://github.com/Mediaportal-Plugin-Team/PureVisionHD) | [forum](https://forum.team-mediaportal.com/forums/purevision.258/) | 2026-11-28 PureVisionHD 1080 |
| PureVisionHD Blue | not tested | 5.1 | 2012-01-24 | - | catavolt | [github.com/Mediaportal-Plugin-Team/PureVisionHD](https://github.com/Mediaportal-Plugin-Team/PureVisionHD) | [forum](https://forum.team-mediaportal.com/forums/purevision.258/) | 2026-11-28 PureVisionHD 1080 |
| Black Glass | not tested | 2.8.1 | 2012-01-01 | - | Tgx | [github.com/Mediaportal-Plugin-Team/BlackGlass](https://github.com/Mediaportal-Plugin-Team/BlackGlass) | [forum](https://forum.team-mediaportal.com/forums/black-glass.456/) | 2016-01-30 TV Series new/unwatched overlay not showi... |
| Black Glass HD | not tested | 2.8.1 | 2012-01-01 | - | Tgx | [github.com/Mediaportal-Plugin-Team/BlackGlass](https://github.com/Mediaportal-Plugin-Team/BlackGlass) | [forum](https://forum.team-mediaportal.com/forums/black-glass.456/) | 2016-01-30 TV Series new/unwatched overlay not showi... |
| Black Glass Nova | not tested | 1.5.0 | 2011-12-23 | - | Tgx | [github.com/Mediaportal-Plugin-Team/BlackGlass](https://github.com/Mediaportal-Plugin-Team/BlackGlass) | [forum](https://forum.team-mediaportal.com/forums/black-glass.456/) | 2016-01-30 TV Series new/unwatched overlay not showi... |
| Xmas AddOn for Default wide skin | not tested | 2011 | 2011-12-22 | - | ysmp | - | [forum](https://forum.team-mediaportal.com/forums/default-skins-feedback.541/) | - |
| Xmas AddOn for Defaut (4x3) skin | not tested | 2011 | 2011-12-13 | - | ysmp | - | [forum](https://forum.team-mediaportal.com/forums/default-skins-feedback.541/) | - |
| Fidelity Skin | not tested | 1.4.0.0 | 2011-10-06 | - | Harley | - | [forum](https://forum.team-mediaportal.com/forums/fidelity.527/) | 2013-04-03 Fidelity version 1.5 (Unofficial) |
| Weather Backdrops for BleazleWide V8.1 | not tested | 1 | 2010-11-01 | - | Bleazle | - | [forum](https://forum.team-mediaportal.com/forums/bleazle.311/) | 2015-02-20 BleazleWide V8.1.1.0 for MP 1.1.x |
| Black & White 1080 | not tested | 1.6 | 2010-10-30 | - | aj1405 | - | [forum](https://forum.team-mediaportal.com/forums/black-white-1080p.286/) | 2013-08-13 Black &amp; White 1080 v1.6 |
| BleazleWide 8.1.1.0 | not tested | 8.1.1.0 | 2010-10-30 | - | Bleazle | - | [forum](https://forum.team-mediaportal.com/forums/bleazle.311/) | 2015-02-20 BleazleWide V8.1.1.0 for MP 1.1.x |
| Maya Skin | not tested | 1.0 | 2010-10-30 | - | dlarge500 | - | [forum](https://forum.team-mediaportal.com/forums/maya.520/) | 2024-11-14 MayaHD 1.6.0.0 stable ***09.10.2014*** fo... |
| Xface Skin | not tested | 1.9 | 2010-10-30 | - | Harley | - | [forum](https://forum.team-mediaportal.com/forums/xface.251/) | 2012-07-24 Xface Version 1.9 ready for download 27.7... |
| CLR | not tested | 1.1 | 2010-10-25 | - | cul8er | - | [forum](https://forum.team-mediaportal.com/forums/mediaportal-1-skins.50/) | - |
| Black Glass Nova HD | not tested | 1.5.0 | - | - | Tgx | [github.com/Mediaportal-Plugin-Team/BlackGlass](https://github.com/Mediaportal-Plugin-Team/BlackGlass) | [forum](https://forum.team-mediaportal.com/forums/black-glass.456/) | 2016-01-30 TV Series new/unwatched overlay not showi... |
| Four2Three | not tested | 1.0 | - | - | catavolt | - | [thread](https://forum.team-mediaportal.com/threads/support-thread-for-four2three.132766/#post-1161491) | - |
| Original Weather Logo(s)Pack | not tested | 1.0.0.0 | - | - | RicDigital | - | [forum](https://forum.team-mediaportal.com/forums/mediaportal-1-skins.50/) | - |
| X-Factor | not tested | - | - | - | cul8er | - | [forum](https://forum.team-mediaportal.com/forums/x-factor.316/) | 2014-06-12 x-factor 2 modification |

## 2. Plugins running on MediaPortal 1.39

| Plugin | 1.39 compatibility | Version | Last change | Last change before 1.39 | Source | Support | Effort | Note |
|---|---|---|---|---|---|---|---|---|
| Ares | 1.39 (c) | 1.4.0.999 | 2026-12-15 | - | [github.com/gheitmann/Ares](https://github.com/gheitmann/Ares) | - | - | skin+AresPlugin (fonts/textures/paths fixed), x86 and x64 verified |
| AtmoLight | 1.39 (c) | 1.18.6.999 | 2026-12-15 | 1.18.6.0, 2016-09-21 | [github.com/gheitmann/AtmoLight](https://github.com/gheitmann/AtmoLight) | [thread](https://forum.team-mediaportal.com/threads/atmolight-1-15-1-0-2015-01-12.125633) | - | AnyCPU + Core 3.0.1.0: SharpDX.Direct3D9 frame capture replaces Managed DirectX/SlimDX and native AtmoDXUtil.dll; x64+x86 client loads and starts (AtmoLight 1.18.6.999, Core 3.0.1.0, API receiver started); capture path needs playback/LED target; MPE1 |
| Clickfinder ProgramGuide | 1.39 (c) | 1.6.4.999 | 2026-12-15 | 1.0.6.0, 2012-10-18 | [github.com/gheitmann/ClickfinderProgramGuide](https://github.com/gheitmann/ClickfinderProgramGuide) | [thread](https://forum.team-mediaportal.com/threads/clickfinder-programguide-1-0-0-0-beta.108586/#post-872542) | - | AnyCPU VB port of 1.6.4.0; old Jet code was dead upstream, no native 32-bit dependency; x64/x86 client load verified; needs TV Movie EPG Import++ data (TvMovieProgram table) for guide entries; MPE1, optional legacy skins |
| EPG Cleaner & Schedule Repair | 1.39 (c) | 1.0.3.999 | 2026-12-15 | 1.0.2.0, 2016-05-20 | [github.com/gheitmann/EpgCleaner](https://github.com/gheitmann/EpgCleaner) | [thread](https://forum.team-mediaportal.com/threads/plugin-epg-cleaner-schedule-repair.133416) | S-M | clean-room rebuild (CompatibleVersion attribute added); verified in the real TV Server 1.39 x64: loads, starts (event hook), clean stop |
| HTPCInfo | 1.39 (c) | 2.0.9 | 2026-12-15 | 1.14.1, 2016-02-20 | [github.com/gheitmann/HTPCInfo](https://github.com/gheitmann/HTPCInfo) | - | - | all 64 strings in 12 languages: 1.x templates plus completed/missing translations incl. rewritten Greek, MediaPortal gui/language selection; x64 verified en/de/fr/el |
| MP-TVSeries | 1.39 (c) | 4.5.1.999 | 2026-12-15 | 4.3.6.0, 2020-01-24 | [github.com/gheitmann/MP-TVSeries](https://github.com/gheitmann/MP-TVSeries) | - | - | port of master 4.5.1.764, x86 and x64 verified |
| MyPrograms | 1.39 (c) | 1.0.1.999 | 2026-12-15 | 1.0.1.0 | [github.com/gheitmann/MyPrograms](https://github.com/gheitmann/MyPrograms) | - | - | port of 1.0.1.0; Common.GUIPlugins, SharpDX, x86 and x64 verified |
| NetworkDriveReconnector | 1.39 (c) | 0.5.999 | 2026-12-15 | 0.5, 2012-01-07 | [github.com/gheitmann/NetworkDriveReconnector](https://github.com/gheitmann/NetworkDriveReconnector) | - | - | clean-room rebuild (WNetAddConnection2, setup dialog), x86 and x64 verified |
| RadioTime | 1.39 (c) | 0.7.0.999 | 2026-12-15 | 1.2.5.82, 2014-09-04 | [github.com/gheitmann/RadioTime](https://github.com/gheitmann/RadioTime) | - | - | port of 0.7.0.0, CompatibleVersion, BASS ns, x86 and x64 verified |
| SubCentral | 1.39 (c) | 1.2.7.999 | 2026-12-15 | 2023-06-24 | [github.com/gheitmann/SubCentral](https://github.com/gheitmann/SubCentral) | - | - | SubtitleDownloader 3.1.4, NLog merge, x86 and x64 verified |
| Subtitle Downloader | 1.39 (c) | 3.2.0.999 | 2026-12-15 | 3.2.0, 2025-07-04 | [github.com/gheitmann/SubtitleDownloader](https://github.com/gheitmann/SubtitleDownloader) | [thread](https://forum.team-mediaportal.com/threads/subtitledownloader.71651) | - | net40 AnyCPU merged DLL, upstream extension id: x64+x86 runtime test - factory lists 5 providers, TvSubtitles episode search + SaveSubtitle downloads .srt 21 KB; Subdl/OpenSubtitles 403, Podnapisi DNS dead, MovieSubtitles site error (external); MPE1 |
| Update Control | 1.39 (c) | 1.9.1.999 | 2026-12-15 | 1.9.1, 2016-02-20 | [github.com/gheitmann/UpdateControl](https://github.com/gheitmann/UpdateControl) | - | - | clean-room rebuild (Windows Update Agent query, skin properties), x86 and x64 verified |
| World Weather | 1.39 (c) | 1.3.1.999 | 2026-12-15 | 1.9.1, 2016-02-20 | [github.com/gheitmann/WorldWeather](https://github.com/gheitmann/WorldWeather) | - | S-M | clean-room successor World Weather (SharpDX) 1.3.1.999 (Open-Meteo default, optional OpenWeatherMap with own API key; window 7977; forecast incl. hourly trend icons, images, feeds, astronomy, calendar, 5-year history incl. hourly pressure/humidity, charts dark/light, en/de); x86/x64 verified |
| Audio Switcher | 1.39 (c) | 1.1.3.5 | 2026-12-14 | 1.1.3.5, 2016-10-29 | [github.com/gheitmann/AudioSwitcher](https://github.com/gheitmann/AudioSwitcher) | [thread](https://forum.team-mediaportal.com/threads/audio-switcher-easily-change-audio-device-via-context-menu-using-remote-key.134209) | - | ships its two AudioApi assemblies |
| Fanart Handler | 1.39 (c) | 4.0.5.999 | 2026-12-14 | 4.0.2.260, 2018-02-24 | [github.com/gheitmann/FanartHandler](https://github.com/gheitmann/FanartHandler) | - | - | - |
| IMDb+ | 1.39 (c) | 2.1.0.581 | 2026-12-14 | 2.1.0.291, 2020-01-21 | [github.com/gheitmann/IMDbPlus](https://github.com/gheitmann/IMDbPlus) | - | - | needs Moving Pictures |
| Latest Media Handler | 1.39 (c) | 2.5.0.2026 | 2026-12-14 | 2.3.0.65, 2018-02-28 | [github.com/gheitmann/LatestMediaHandler](https://github.com/gheitmann/LatestMediaHandler) | - | - | - |
| Moving Pictures | 1.39 (c) | 1.9.0.1 | 2026-12-14 | 1.8.4.1, 2020-01-25 | [github.com/gheitmann/MovingPictures](https://github.com/gheitmann/MovingPictures) | - | S | upstream master, loads in x86 and x64 |
| My Lyrics | 1.39 (c) | 2.2.2.311 | 2026-12-14 | 1.8.0, 2024-10-27 | [github.com/gheitmann/MyLyrics](https://github.com/gheitmann/MyLyrics) | - | - | x86 and x64 verified |
| MyMenu | 1.39 (c) | 1.5.0.0 | 2026-12-14 | 1.5.0, 2013-12-27 | [github.com/gheitmann/MyMenu](https://github.com/gheitmann/MyMenu) | - | - | - |
| MyShares | 1.39 (c) | 0.1.1.0 | 2026-12-14 | 0.1.1.0, 2011-10-15 | [github.com/gheitmann/MyShares](https://github.com/gheitmann/MyShares) | - | - | - |
| MySleepTimer | 1.39 (c) | 2.0.3.0 | 2026-12-14 | 2.0.3.0, 2015-01-28 | [github.com/gheitmann/MySleepTimer](https://github.com/gheitmann/MySleepTimer) | [thread](https://forum.team-mediaportal.com/threads/mysleeptimer.47353) | - | - |
| Trailers | 1.39 (c) | 1.3.5.126 | 2026-12-14 | 1.3.0.1, 2020-02-23 | [github.com/gheitmann/Trailers](https://github.com/gheitmann/Trailers) | [thread](https://forum.team-mediaportal.com/threads/new-trailers-plugin.122644) | - | needs OnlineVideos |
| Trakt | 1.39 (c) | 6.0.7.999 | 2026-12-14 | 6.0.3.0, 2020-01-04 | [github.com/gheitmann/Trakt](https://github.com/gheitmann/Trakt) | - | S | based on 6.0.7.466, loads in x86 and x64 |
| Video Background Auto Switcher | 1.39 (c) | 1.0.5.1 | 2026-12-14 | - | [github.com/gheitmann/VideoBackgroundAutoSwitcher](https://github.com/gheitmann/VideoBackgroundAutoSwitcher) | - | - | - |
| WifiRemote | 1.39 (c) | 0.8.5.2026 | 2026-12-14 | 0.8.5.1, 2024-01-30 | [github.com/gheitmann/WifiRemote](https://github.com/gheitmann/WifiRemote) | - | - | - |
| GUIWikipedia | 1.39 (c) | 1.39.0.6 | 2026-12-10 | - | [github.com/gheitmann/GUIWikipedia](https://github.com/gheitmann/GUIWikipedia) | - | - | own port |
| MailTip | 1.39 (c) | 2.1.0 | 2026-12-10 | 1.4.1, 2016-02-20 | [github.com/gheitmann/MailTip](https://github.com/gheitmann/MailTip) | [thread](https://forum.team-mediaportal.com/threads/mailtip-plugin-v0-3-13-for-mediaportal-1-3-0-and-higher.123070) | - | own port |
| MediaTip | 1.39 (c) | 2.1.0 | 2026-12-10 | 1.9.1, 2016-02-20 | [github.com/gheitmann/MediaTip](https://github.com/gheitmann/MediaTip) | - | - | own port |
| ShowTimes | 1.39 (c) | 1.5.5 | 2026-12-10 | 3.4.3, 2020-03-25 | [github.com/gheitmann/ShowTimes](https://github.com/gheitmann/ShowTimes) | [thread](https://forum.team-mediaportal.com/threads/showtimes-plugin-suite-v3-4-3-2017-01-09.85266) | - | own port |
| World News | 1.39 (c) | 2.1.0 | 2026-12-10 | 1.3.1, 2016-02-20 | [github.com/gheitmann/WorldNews](https://github.com/gheitmann/WorldNews) | [thread](https://forum.team-mediaportal.com/threads/worldnews-plugin-v0-9-0-for-mediaportal-1-6-0-and-higher.127765) | - | - |
| World Places | 1.39 (c) | 2.1.5 | 2026-12-10 | 1.1.1, 2016-02-20 | [github.com/gheitmann/WorldPlaces](https://github.com/gheitmann/WorldPlaces) | [thread](https://forum.team-mediaportal.com/threads/worldplaces-plugin-v0-5-0-for-mediaportal-1-6-0-and-higher.130597) | - | webcam source is dead |
| APOD | 1.39 (c) | 1.0.7.0 | 2026-12-06 | 1.0.5.4, 2013-07-17 | [github.com/gheitmann/APODPlugin](https://github.com/gheitmann/APODPlugin) | [thread](https://forum.team-mediaportal.com/threads/apod-astronomy-picture-of-the-day-plugin.117456) | - | own port |
| Bing Image | 1.39 (c) | 1.0.4 | 2026-12-06 | 1.4.1, 2016-02-20 | [github.com/gheitmann/BingImage](https://github.com/gheitmann/BingImage) | [thread](https://forum.team-mediaportal.com/threads/bing-image-plugin-v0-1-6-for-mediaportal-1-6-0-and-higher.126227) | - | own port |
| Power Control | 1.39 (c) | 1.0.1 | 2026-12-06 | 1.9.1, 2016-02-20 | [github.com/gheitmann/PowerControl](https://github.com/gheitmann/PowerControl) | - | - | own port |
| Screen Control | 1.39 (c) | 1.0.2 | 2026-12-06 | 1.9.1, 2016-02-20 | [github.com/gheitmann/ScreenControl](https://github.com/gheitmann/ScreenControl) | - | - | own port |
| Sleep Control | 1.39 (c) | 1.0.1 | 2026-12-06 | 1.9.1, 2016-02-20 | [github.com/gheitmann/SleepControl](https://github.com/gheitmann/SleepControl) | - | - | own port |
| VoiceMemo | 1.39 (c) | 1.0.1 | 2026-12-06 | 1.9.1, 2016-02-20 | [github.com/gheitmann/VoiceMemo](https://github.com/gheitmann/VoiceMemo) | [thread](https://forum.team-mediaportal.com/threads/voicememo-plugin-v1-0-0-for-mediaportal-1-2-0-and-higher.98560) | - | - |
| Volume Control | 1.39 (c) | 1.0.1 | 2026-12-06 | 1.9.1, 2016-02-20 | [github.com/gheitmann/VolumeControl](https://github.com/gheitmann/VolumeControl) | - | - | - |
| World Clock | 1.39 (c) | 2.0.0 | 2026-12-06 | 1.9.1, 2016-02-20 | [github.com/gheitmann/WorldClock](https://github.com/gheitmann/WorldClock) | - | - | clean-room rebuild |
| OnlineVideos | 1.39 (c) | 2.9.2 | 2026-11-25 | 2.9.2.0, 2026-09-21 | [github.com/MediaPortal/mp-onlinevideos2](https://github.com/MediaPortal/mp-onlinevideos2) | - | - | required by Trailers |
| LogoManager | 1.39 (c) | 1.0.0.3 | 2026-10-16 | 1.0.0.3, 2022-11-27 | [github.com/gheitmann/logomanager-php](https://github.com/gheitmann/logomanager-php) | [thread](https://forum.team-mediaportal.com/threads/logomanager-0-0-0-4-23-12-2013.119376) | - | own port |
| Extensions | 1.39 (c) | 1.5.0.43 | 2026-07-16 | 1.2.2.199, 2014-04-28 | [github.com/Mediaportal-Plugin-Team/mpei-plugin](https://github.com/Mediaportal-Plugin-Team/mpei-plugin) | - | - | MPEI 1.6.0.8 |
| TV-Movie EPG Import++ | 1.39 (c) | 1.7.0.84 | 2025-08-08 | 2012-11-13 | [github.com/Mediaportal-Plugin-Team/TV-Movie-EPG-Import-PP](https://github.com/Mediaportal-Plugin-Team/TV-Movie-EPG-Import-PP) | - | - | official v1.7.0.84 (x86/x64, Aug 2025): verified in the real TV Server 1.39 x64: loads, starts (started all; enrichEPG 1.6.4.1), clean stop |
| Global Music Search | 1.39 (c) | 2.1.0.12 | 2025-05-02 | 2.0.0.74, 2014-02-19 | [github.com/Mediaportal-Plugin-Team/global-music-search](https://github.com/Mediaportal-Plugin-Team/global-music-search) | [thread](https://forum.team-mediaportal.com/threads/global-music-search-v1-8-0-2013-05-12.24057) | - | official release, loads in x86 and x64 |
| TVServerKodi | 1.39 (c) | 1.25.0.143 | 2025-04-30 | - | [github.com/Mediaportal-Plugin-Team/TVServerKodi](https://github.com/Mediaportal-Plugin-Team/TVServerKodi) | - | - | official v1.25.0.143 (x86/x64): verified in the real TV Server 1.39 x64: loads, starts (Start listening on port 9596), clean stop |
| InfoService | 1.39 (c) | 1.9.0.81 | 2025-03-20 | 1.8.5, 2023-05-16 | [github.com/Mediaportal-Plugin-Team/InfoService](https://github.com/Mediaportal-Plugin-Team/InfoService) | - | - | official release, loads in x86 and x64 |
| Schedules Direct | 1.39 (c) | 1.13.0.41 | 2025-03-20 | 1.11.0, 2015-04-05 | [github.com/Mediaportal-Plugin-Team/mediaportal-schedulesdirect](https://github.com/Mediaportal-Plugin-Team/mediaportal-schedulesdirect) | - | - | official v1.13.0.41 / plugin 1.11.0.2: verified in the real TV Server 1.39 x64: loads, starts (creates its settings rows), clean stop; live guide download untested (no account) |
| ComSkip Monitored | 1.39 (c) | 1.0.2.999 | 2025-02-28 | 2013-08-19 | [github.com/erikkaashoek/Comskip](https://github.com/erikkaashoek/Comskip) | [thread](https://forum.team-mediaportal.com/threads/comskipmonitored-tvserver-plugin.107127) | S | clean-room rebuild (baseline skips old recordings, missing-exe log throttled, CompatibleVersion); verified in the real TV Server 1.39 x64: loads, starts, clean stop |
| World Weather Lite (SharpDX) | 1.39 (c) | 1.3.4 | 2024-01-28 | 1.3.4, 2024-01-28 | - | [thread](https://forum.team-mediaportal.com/threads/world-weather-lite-sharpdx-1-1-0.141119) | 0 | x64, SharpDX: loads in the 1.39 x64 client (file version 1.3.4.0, 1213 ms); its source repo epbk/MediaPortal-1-Plugins is 404, but the binary is unobfuscated (60 readable types, ILSpy-recoverable); installs HtmlAgilityPack 1.11.46 into %Base% |
| SkinInfo | 1.39 (c) | 1.0.0 | 2023-11-23 | 1.0.0, 2023-11-23 | - | - | - | official release by PBK, AnyCPU, loads in x86 and x64 |
| MovPicNFO | 1.39 (c) | 1.6.0.999 | 2019-03-21 | 1.6.0.0, 2013-12-31 | [github.com/Scrounger/movpicnfo](https://github.com/Scrounger/movpicnfo) | [thread](https://forum.team-mediaportal.com/threads/movpicnfo-v-1-0-1-1.108725) | - | x86, standalone tool, needs admin, build and start verified on 1.39 |
| My Films | 1.39 (c) | 6.1.2.999 | 2017-10-08 | 2015-10-25 | [github.com/GuzziMP/my-films](https://github.com/GuzziMP/my-films) | - | L | NLog 1.0, MediaInfoWrapper, WScript.Shell late binding, x86 and x64 verified |
| TsBufferExtractor | 1.39 (c) | 0.6.2.999 | 2017-05-27 | 0.6.2.0, 2017-05-27 | [github.com/regeszter/TsBufferExtractor](https://github.com/regeszter/TsBufferExtractor) | [thread](https://forum.team-mediaportal.com/threads/tsbufferextractor-plugin-for-tvserver.125776) | M | verified in the real TV Server 1.39 x64: loads, starts, HTTP channel port 9998 open, clean stop |
| MPCleaner | 1.39 (c) | 1.1.1 | 2016-09-14 | 1.1.0.22, 2021-10-30 | [github.com/m3rcury/MPCleaner](https://github.com/m3rcury/MPCleaner) | [thread](https://forum.team-mediaportal.com/threads/mpcleaner-plugin-to-delete-images-from-your-thumbs-folder-that-are-no-longer-in-use.108953) | - | port of 1.1.0.16, SQLite 1.0.117 refs, x86 and x64 verified |
| TVWishList | 1.39 (c) | 1.4.6.999 | 2016-02-03 | 1.4.5.0, 2016-02-03 | [github.com/huha001/TvWishList](https://github.com/huha001/TvWishList) | - | M | client loads in x86/x64; TV Server DLL verified in the real TV Server 1.39 x64; fixed stop hang (pipe Connect(500), AnyCPU) |
| Intelligent Frame Correction | 1.39 (c) | 2.0.4.999 | 2015-03-26 | 2.0.4, 2013-12-14 | [github.com/Marvman/intelligent-frame-correction](https://github.com/Marvman/intelligent-frame-correction) | - | - | DirectX-using entfernt, AnyCPU, x86 and x64 verified |
| mpNZB | 1.39 (c) | 1.5.5.999 | 2013-07-08 | 1.5.5, 2013-07-08 | [github.com/Shukuyen/mpNZB](https://github.com/Shukuyen/mpNZB) | - | - | AnyCPU build, destinations fixed, x86 and x64 verified; bundled sites are from 2013 |
| MultiShortcut | 1.39 (c) | 2.7.0.0 | - | - | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MultiShortcut/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MultiShortcut/) | - | - | ISetupForm cast fix, x86 and x64 verified |

## 3. Builds against 1.39, runtime test still open

| Plugin | 1.39 compatibility | Version | Last change | Last change before 1.39 | Source | Support | Effort | Note |
|---|---|---|---|---|---|---|---|---|

## 4. No port needed

| Plugin | 1.39 compatibility | Version | Last change | Last change before 1.39 | Source | Support | Effort | Note |
|---|---|---|---|---|---|---|---|---|
| MPTagThat | no port needed | 1.0.0.466 | 2023-12-14 | - | [github.com/MediaPortal/MPTagThat-2](https://github.com/MediaPortal/MPTagThat-2) | - | 0 | standalone tool, not an MP plugin |
| MPTvScheduler for Android | no port needed | 1.5.17 | 2018-09-27 | - | - | [thread](https://forum.team-mediaportal.com/threads/mpextended-mobil-access-for-mp2-only-for-tv-access.137797) | 0 | external Android client app (MPExtended); not an MP plugin |
| TvPortal for AppleTV | no port needed | 1.9 | 2018-06-01 | - | - | [thread](https://forum.team-mediaportal.com/threads/tvportal-appletv-tv-frontend.134847) | 0 | external tvOS client app (MPExtended); not an MP plugin |
| TvPortal for iOS | no port needed | 1.9 | 2018-06-01 | - | - | - | 0 | external iOS client app (MPExtended); not an MP plugin |
| HTPCInfo Gauge Image Creator | no port needed | 1.1.1 | 2016-02-20 | - | [github.com/gheitmann/HTPCInfo](https://github.com/gheitmann/HTPCInfo) | [thread](https://forum.team-mediaportal.com/threads/htpcinfo-plugin-v1-11-3-for-mediaportal-1-3-0-and-higher.68791) | 0 | standalone EXE, no MediaPortal binding |
| World Weather Lite | no port needed | 1.7.1 | 2016-02-20 | - | - | [thread](https://forum.team-mediaportal.com/threads/worldweather-lite.115486) | 0 | ships with the 1.39 x64 setup (AnyCPU) |
| HTPCInfo TVServer Monitor | no port needed | 1.3.0 | 2016-01-16 | - | [github.com/gheitmann/HTPCInfo](https://github.com/gheitmann/HTPCInfo) | - | 0 | its job is done by HTPCInfo 2.x |
| EasyMote | no port needed | 1.9.0.0 | 2015-09-12 | - | - | [thread](https://forum.team-mediaportal.com/threads/easymote-plug-in.107102) | 0 | external Android remote app; easymote.com gone; not an MP plugin |
| MPCoreChanger | no port needed | 1.5.0.0 | 2014-02-24 | - | [github.com/ambilight-4-mediaportal/MPCoreChanger](https://github.com/ambilight-4-mediaportal/MPCoreChanger) | - | 0 | obsolete: Core.dll changes included since MP 1.6 |
| PowerScheduler++ | no port needed | 1.4.0.1 | 2013-07-07 | - | [github.com/MediaPortal/MediaPortal-1](https://github.com/MediaPortal/MediaPortal-1) | - | 0 | part of the MediaPortal core since 1.5 |
| aMPdroid | no port needed | 1.1.0 | 2012-11-29 | - | [code.google.com/archive/p/a-mp-droid/](https://code.google.com/archive/p/a-mp-droid/) | - | 0 | external Android client (WifiRemote/GMA); not an MP plugin |
| xpTunes | no port needed | 0.0.0.7 | 2012-09-08 | - | - | - | 0 | Windows Sidebar gadget; not an MP plugin |
| HECo - Home Entertainment Control | no port needed | 1.0.0 | - | - | - | [thread](https://forum.team-mediaportal.com/threads/heco-home-entertainment-control-app.126818) | 0 | external client app (hecp-app.com); not an MP plugin |
| iPiMP | no port needed | 5.1.0 | - | - | [code.google.com/archive/p/ipimp/](https://code.google.com/archive/p/ipimp/) | - | 0 | external ASP.NET web interface (IIS); not an MP1 plugin |

## 5. Portable with small effort (S, up to 2 person-days)

| Plugin | 1.39 compatibility | Version | Last change | Last change before 1.39 | Source | Support | Effort | Note |
|---|---|---|---|---|---|---|---|---|
| MPSync | portable S | 1.0.0.24 | 2024-04-17 | - | [github.com/Mediaportal-Plugin-Team/MPSync](https://github.com/Mediaportal-Plugin-Team/MPSync) | [thread](https://forum.team-mediaportal.com/threads/plugin-mpsync-mediaportal-synchronization.117417/#post-975411) | S | Mediaportal-Plugin-Team/MPSync AnyCPU (v1.0.5.124, 2024) |
| DVDArt Plugin | portable S | 1.0.4.6 | 2023-04-12 | - | [github.com/Mediaportal-Plugin-Team/DVDArt](https://github.com/Mediaportal-Plugin-Team/DVDArt) | [thread](https://forum.team-mediaportal.com/threads/dvdart-plugin-that-scrapes-fanart-tv-for-dvd-cover-art-of-you-movie-collection-in-movingpictures.112847) | S | Mediaportal-Plugin-Team/DVDArt AnyCPU (v1.0.5.108, 2024) |
| MyVideo Importer | portable S | 1.0.1.9 | 2020-05-09 | - | [github.com/andrewjswan/mediaportal-myvideo-importer](https://github.com/andrewjswan/mediaportal-myvideo-importer) | - | S | andrewjswan/mediaportal-myvideo-importer AnyCPU (v1.0.1.19) |
| Axis Cameras | portable S | 1.1.3.0 | 2015-02-08 | - | [code.google.com/archive/p/axis-camera-mpplugin/](https://code.google.com/archive/p/axis-camera-mpplugin/) | - | S | Google Code source archive; camera stream viewer |
| ShortCut'er | portable S | 2.1.3 | 2015-02-01 | - | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/ShortCuter&amp;SkinEditor/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/ShortCuter&amp;SkinEditor/) | [thread](https://forum.team-mediaportal.com/threads/shortcuter-plugin-v2.121721) | S | SVN ShortCuter&SkinEditor; keyboard shortcuts |
| WatchedSynchronizer | portable S | 0.5.4.3 | 2015-01-28 | - | [github.com/antihero05/WatchedSynchronizer](https://github.com/antihero05/WatchedSynchronizer) | [thread](https://forum.team-mediaportal.com/threads/plugin-watchedsyn.129230) | S | github.com/antihero05/WatchedSynchronizer; deprecated upstream |
| BackupSettings | portable S | 1.2.2.13 | 2014-10-12 | - | [github.com/Mediaportal-Plugin-Team/BackupSettings](https://github.com/Mediaportal-Plugin-Team/BackupSettings) | - | S | Mediaportal-Plugin-Team/BackupSettings AnyCPU (v1.3.0.29, 2025) |
| MusicInfoHandler | portable S | 3.0 | 2014-09-26 | - | [code.google.com/archive/p/musicinfohandler/](https://code.google.com/archive/p/musicinfohandler/) | [thread](https://forum.team-mediaportal.com/threads/musicinfo-handler.127760) | S | Google Code source archive; background metadata scraper |
| MicasaVerde Vera Controller | portable S | 1.2.0.1 | 2014-08-18 | - | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/VeraControl/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/VeraControl/) | - | S | SVN VeraControl; Vera HTTP scene control |
| FRITZ!Box Manager | portable S | 1.0.0.4786 | 2014-04-21 | - | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/FritzBox/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/FritzBox/) | [thread](https://forum.team-mediaportal.com/threads/fritz-box-manager-deutsches-forum.103178) | S | SVN FritzBox; FRITZ!Box call/info integration |
| YAC Listener Caller-ID | portable S | 1.1.4.2 | 2014-01-30 | - | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/CallerId/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/CallerId/) | [thread](https://forum.team-mediaportal.com/threads/yac-listener-caller-id.124247) | S | SVN CallerId; YAC caller ID client |
| WiFiManager | portable S | 1.1.0 | 2013-09-22 | - | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/WiFiManager/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/WiFiManager/) | - | S | SVN WiFiManager; WLAN connect UI |
| Hebrew Subtitle Downloader | portable S | 2.2.3.144 | 2013-09-02 | - | [code.google.com/archive/p/hebrewsubtitledownloader/](https://code.google.com/archive/p/hebrewsubtitledownloader/) | - | S | Google Code source archive; SubtitleDownloader provider |
| Message Plugin | portable S | 1.0.1.1 | 2013-06-29 | - | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MessagePlugin/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MessagePlugin/) | [thread](https://forum.team-mediaportal.com/threads/message-plugin.120102) | S | SVN MessagePlugin; old messaging plugin |
| mp-transmission | portable S | 0.2.2 | 2013-06-20 | - | [github.com/bushbrother/mp-transmission](https://github.com/bushbrother/mp-transmission) | [thread](https://forum.team-mediaportal.com/threads/release-mp-transmission-a-transmission-torrent-plugin.103772) | S | github.com/bushbrother/mp-transmission; Transmission RPC |
| W7 Caller ID | portable S | 3.0.1.0 | 2013-03-12 | - | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/CallerId/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/CallerId/) | - | S | SVN CallerId; W7 Caller ID client |
| NotificationBar | portable S | 0.8.3.0 | 2012-08-05 | - | [code.google.com/archive/p/mpnotificationbar/](https://code.google.com/archive/p/mpnotificationbar/) | - | S | Google Code source archive; global notification bar |
| One Button Music | portable S | 2.0.2 | 2011-11-28 | - | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/OneButtonMusic/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/OneButtonMusic/) | - | S | SVN OneButtonMusic; play-key handling |
| Music Rating Updater | portable S | 1.0.1 | 2011-09-21 | - | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MusicRatingUpdater/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MusicRatingUpdater/) | - | S | SVN MusicRatingUpdater; writes ratings to tags |
| MyVolume | portable S | 1.0.6 | 2011-09-08 | - | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyVolume/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyVolume/) | - | S | SVN MyVolume; per-channel volume values |
| ListeningTo | portable S | 0.5 | 2011-04-22 | - | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/ListeningTo/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/ListeningTo/) | - | S | SVN ListeningTo; listening-status integration |
| MusicBrainzRating | portable S | 1.1 | 2011-04-22 | - | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MusicBrainzRating/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MusicBrainzRating/) | - | S | SVN MusicBrainzRating; rating submit |
| Android Remote | portable S | 0.2.4 | 2011-02-04 | - | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/AndroidRemote/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/AndroidRemote/) | - | S | SVN AndroidRemote; web-server remote; retarget + MPE1 |
| MyPipes | portable S | 0.1.0.0 | 2010-10-31 | - | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyPipes/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyPipes/) | - | S | SVN MyPipes; puzzle game; retarget + MPE1 |
| Connect 4 | portable S | 0.4.1 | 2010-10-30 | - | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Connect4/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Connect4/) | - | S | SVN Connect4; simple game; retarget + MPE1 |
| Yahtzee | portable S | 0.3 | 2010-10-30 | - | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Yahtzee/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Yahtzee/) | - | S | SVN Yahtzee; dice game; retarget + MPE1 |
| MyAlarm | portable S | 2.9.3.3668 | 2010-10-28 | - | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyAlarm/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyAlarm/) | - | S | SVN MyAlarm; local alarm/reminder |
| Frustration | portable S | 0 | 2010-10-26 | - | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Frustration/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Frustration/) | - | S | SVN Frustration; simple game; retarget + MPE1 |
| Hexxagon | portable S | 0.4.1 | - | - | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyHexxagon/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyHexxagon/) | - | S | SVN MyHexxagon; simple game; retarget + MPE1 |
| My Emulators | portable S | 3.3 | - | - | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyEmulators/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyEmulators/) | - | S | SVN MyEmulators; external emulator launcher |
| My MPlayer | portable S | 1.1.0 | - | - | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyMPlayer/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyMPlayer/) | - | S | SVN MyMPlayer; external MPlayer window |
| my TvNiveauChecker | portable S | 0.8.4.5 | - | - | [code.google.com/archive/p/mytvniveauchecker/](https://code.google.com/archive/p/mytvniveauchecker/) | [thread](https://forum.team-mediaportal.com/threads/my-tvniveauchecker.123244) | S | Google Code source archive; blocks configured TV programs |
| MySports | portable S | 1.0.0.0 | - | - | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Sport/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Sport/) | [thread](https://forum.team-mediaportal.com/threads/mysports-plugin.131737) | S | SVN Sport; TheSportsDB.com API |
| MyTorrents | portable S | 0.70 | - | - | [github.com/Mediaportal-Plugin-Team/mp-mytorrents](https://github.com/Mediaportal-Plugin-Team/mp-mytorrents) | [thread](https://forum.team-mediaportal.com/threads/mytorrents-0-70-stable-updated-13-10-2012.56482) | S | Mediaportal-Plugin-Team/mp-mytorrents updated for 1.39 x64 |
| Spectrum Analyzer | portable S | 2.0.0.10 | - | - | [github.com/andrewjswan/mediaportal.spectrum.analyzer](https://github.com/andrewjswan/mediaportal.spectrum.analyzer) | - | S | andrewjswan/mediaportal.spectrum.analyzer AnyCPU (v2.0.0.22) |

## 6. Portable with medium effort (M, 3 to 10 person-days)

| Plugin | 1.39 compatibility | Version | Last change | Last change before 1.39 | Source | Support | Effort | Note |
|---|---|---|---|---|---|---|---|---|
| My Emulators 2 | portable M | 0.3.3.0 | 2021-04-09 | - | [github.com/brownard/MyEmulators2](https://github.com/brownard/MyEmulators2) | - | M | SVN MyEmulators + github.com/brownard/MyEmulators2; rework |
| CentralizedDatabase | portable M | 0.6.0.4 | 2015-02-14 | - | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/CentralizedDatabase/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/CentralizedDatabase/) | [thread](https://forum.team-mediaportal.com/threads/centralizeddatabase.129630) | M | SVN CentralizedDatabase; multi-HTPC DB/folder sync |
| AirPlayer | portable M | 0.5.0.0 | 2014-10-11 | - | [github.com/brownard/ShairportSharp](https://github.com/brownard/ShairportSharp) | [thread](https://forum.team-mediaportal.com/threads/airplayer-airport-express-speaker-emulator.124789) | M | github.com/brownard/ShairportSharp; AirPlay server + MP plugin |
| MyScoreCenter | portable M | 2.12.0.0 | 2014-05-04 | - | [code.google.com/archive/p/scorecenter/](https://code.google.com/archive/p/scorecenter/) | - | M | Google Code source archive; configurable web scraping |
| Canadian Weather Using Environment Canada Content | portable M | 0.9.9.5 | 2012-01-18 | - | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/CanadianWeather/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/CanadianWeather/) | - | M | SVN CanadianWeather; Environment Canada feed URLs to check |
| PureAudio Music Player | portable M | 0.2.4.0 | 2011-10-29 | - | [code.google.com/archive/p/pureaudio-mediaportal-plugin/](https://code.google.com/archive/p/pureaudio-mediaportal-plugin/) | - | M | Google Code source archive; external WASAPI player |
| Download central | portable M | 1.05.101 | 2011-01-03 | - | [code.google.com/archive/p/dlcentral/](https://code.google.com/archive/p/dlcentral/) | - | M | Google Code source archive; download-manager integration |
| Shoutcast Directory | portable M | 0.9.5.0 | - | - | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/ShoutcastDirectory/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/ShoutcastDirectory/) | - | M | SVN ShoutcastDirectory; directory API to update |
| Translator | portable M | 1.0 | - | - | [code.google.com/archive/p/mp-translator/](https://code.google.com/archive/p/mp-translator/) | - | M | Google Code source archive; web translation endpoints to review |

## 7. Not rescuable — separate list

### 7.1 No source code exists

| Plugin | 1.39 compatibility | Version | Last change | Last change before 1.39 | Source | Support | Effort | Note |
|---|---|---|---|---|---|---|---|---|
| MediaPortal IPTV filter and url source splitter | blocked | 2.2.32.9788 | 2026-11-28 | - | [github.com/Mediaportal-Plugin-Team/MPUrlSourceSplitter](https://github.com/Mediaportal-Plugin-Team/MPUrlSourceSplitter) | [thread](https://forum.team-mediaportal.com/threads/merging-mediaportal-url-source-splitter-iptv-filter.121165) | L | MPUrlSourceSplitter repo has README/LICENSE only; DirectShow filter |
| File Explorer | blocked | 1.6.2.0 | 2023-08-17 | - | - | [thread](https://forum.team-mediaportal.com/threads/file-explorer.72076) | L | file manager plugin; no source found |
| WTV Organizer | blocked | 1.0.14.0 | 2022-12-28 | - | - | - | L | no source, TheTVDB v1 gone |
| MPDisplay++ - Avallanche Skin | blocked | 1.0.0.0 | 2017-11-04 | - | - | - | L | skin for discontinued MPDisplay++ host; mpdisplay2.de dead |
| MPDisplay++ - Extended Display/Touchscreen Plugin | blocked | 1.2.0.0 | 2017-07-18 | - | - | [thread](https://forum.team-mediaportal.com/threads/mpdisplay-v0-9-5-0.123027) | L | MPDisplay++ host discontinued; mpdisplay2.de dead; no source |
| World Weather (original) | blocked | 1.9.1 | 2016-02-20 | - | - | - | L | binary only, no repository anywhere |
| MPDisplay++ - Avalon Skin | blocked | 1.1.0.0 | 2016-01-12 | - | - | - | L | skin for discontinued MPDisplay++ host; mpdisplay2.de dead |
| MPDisplay++ - Avallanche Skin (WideScreen) | blocked | 1.0.0.0 | 2015-10-25 | - | - | - | L | skin for discontinued MPDisplay++ host; mpdisplay2.de dead |
| MPDisplay++ - Streamed Skin (Widescreen) | blocked | 1.0.0.0 | 2015-10-25 | - | - | - | L | skin for discontinued MPDisplay++ host; mpdisplay2.de dead |
| MPDisplay++ - StreamedMP Skin | blocked | 1.0.0.0 | 2015-10-25 | - | - | - | L | skin for discontinued MPDisplay++ host; mpdisplay2.de dead |
| TVAnytime | blocked | 1.6.0.5 | 2014-12-25 | - | - | [thread](https://forum.team-mediaportal.com/threads/plugin-tvanytime.117439) | L | no source, x86 SQLite plus IMDb scraping |
| Essential Widescreen | blocked | 0.9.5.2 | 2014-11-24 | - | - | - | L | skin for discontinued MPDisplay++ host; mpdisplay2.de dead |
| Essential | blocked | 0.9.5.2 | 2014-11-24 | - | - | - | L | skin for discontinued MPDisplay++ host; mpdisplay2.de dead |
| EventGhostPlus | blocked | 1.1.3.5 | 2014-11-03 | - | - | [thread](https://forum.team-mediaportal.com/threads/eventghostplus.113463) | L | EventGhost integration; no public source found |
| MediaPortal Url Source Splitter | blocked | 1.0.0.3312 | 2014-08-07 | - | [github.com/Mediaportal-Plugin-Team/MPUrlSourceSplitter](https://github.com/Mediaportal-Plugin-Team/MPUrlSourceSplitter) | - | L | no source in MPUrlSourceSplitter repo; DirectShow filter |
| ARC - Audio Renderer Changer | blocked | 0.9.3 | 2014-07-10 | - | - | - | L | Windows audio endpoint switching; no source |
| Media Slayer | blocked | 1.7.3 | 2014-01-01 | - | - | - | L | no source, encoder orchestration |
| MP Photo Slideshow | blocked | 1.0.0.4 | 2013-10-16 | - | - | [thread](https://forum.team-mediaportal.com/threads/plugin-alpha-mp-photo-slideshow.121708) | L | template slideshow plugin; no source |
| MyWebradio | blocked | 1.4.4.0 | 2013-09-23 | - | - | [thread](https://forum.team-mediaportal.com/threads/webradio-plugin-ohne-tv-test-hilfe-gesucht.118441) | L | bundled station list plugin; no source |
| MP3D | blocked | 1.4 | 2013-08-09 | - | - | [thread](https://forum.team-mediaportal.com/threads/beta-update-2011-10-15-mp3d-render-3d-videos-via-mediaportal.85727) | L | Codeplex project gone; source not published elsewhere |
| iSpy | blocked | 1.1.7.0 | 2013-07-29 | - | - | - | L | legacy iSpy endpoint; no source |
| meteo.hr | blocked | 1.1.1 | 2013-07-21 | - | - | - | L | meteo.hr scrape; no source |
| Smart Playlists | blocked | 1.1.4.7 | 2013-07-07 | - | - | - | L | smart playlist plugin; no source |
| Asterisk Caller ID Lookup | blocked | 0.4 | 2013-06-22 | - | - | [thread](https://forum.team-mediaportal.com/threads/new-plugin-asterisk-caller-id-notify-acid-notify.109939) | L | Asterisk AMI listener; no source |
| WOL-PowerManager | blocked | 0.5.0.4 | 2012-10-01 | - | - | - | L | Wake-on-LAN automation; no source |
| MP Upnp Renderer | blocked | 2.2.0.5 | 2012-07-07 | - | - | - | L | UPnP renderer plugin; no source |
| MP ONLINE MIXES | blocked | 1.0.0.2 | 2012-06-29 | - | - | [thread](https://forum.team-mediaportal.com/threads/new-plugin-mp-online-mixes.108988) | L | SoundCloud mix search; no source |
| RAW Picture Viewer | blocked | 0.3.0.3 | 2012-06-15 | - | - | [thread](https://forum.team-mediaportal.com/threads/raw-viewer-plugin-for-mediaportal-1-2-0.106245) | L | RAW codec viewer; no source |
| MPStreamRipper | blocked | 0.0.1.2 | 2011-11-20 | - | - | - | L | external streamripper frontend; no source |
| Bluray Handler 0.9.7 | blocked | 0.9.7.30 | 2011-10-25 | - | - | - | L | player-factory wrapper; no source |
| HNBTecaj | blocked | 1.1.1 | 2011-09-29 | - | - | - | L | Croatian National Bank rates; no source |
| eventTrigger | blocked | 1.4 | 2011-09-08 | - | - | - | L | htpcsolutions.com gone; no source |
| EndlessCheez | blocked | 1.0.1 | 2011-07-16 | - | - | - | L | MP 1.2 beta game; no source |
| Web Radio Importer | blocked | 0.2.0.0 | 2011-05-10 | - | - | - | L | TV Server stream import plugin; no source |
| MuSh-Stopper | blocked | 1.0.0.1 | 2011-01-07 | - | - | - | L | marked no longer available; no source |
| GuiControlsDemo | blocked | 02 | 2010-11-14 | - | - | - | L | demo plugin for controls; no source |
| Streamradio | blocked | 0.6.5.1 | 2010-10-30 | - | - | - | L | BASS streaming radio plugin; no source |
| DirecTV SHEF IP Control | blocked | 1.2 | - | - | - | - | L | DirecTV SHEF IP control; no source |
| EmailScheduler | blocked | 1.0.6.0 | - | - | - | - | L | development stopped; no public source found |
| MPDisplay++ - Avalon Skin (Widescreen) | blocked | 1.1.0.0 | - | - | - | - | L | skin for discontinued MPDisplay++ host; mpdisplay2.de dead |
| MPDomoticz | blocked | 0.0.0.2 | - | - | - | [thread](https://forum.team-mediaportal.com/threads/mpdomoticz-a-plugin-for-domoticz.126633) | L | Domoticz API; no source |
| MPSeries mover | blocked | 1.0.0.2 | - | - | - | [thread](https://forum.team-mediaportal.com/threads/mpseries-mover.137484) | L | series file mover utility; no source |
| MyChitChat | blocked | 1.0.0 | - | - | - | - | L | MP 1.2 beta plugin; no source |
| Recordings Copier and Deleter | blocked | 1.0.0.0 | - | - | - | - | L | TV Server copy/delete automation; no source |
| Satellite Manager | blocked | 0.0.1 | - | - | - | - | L | satellite tuning web scrape; no source |
| TEMPer | blocked | 1.0.2 | - | - | - | - | L | USB TEMPer sensor plugin; no source |

### 7.2 The external service is gone

| Plugin | 1.39 compatibility | Version | Last change | Last change before 1.39 | Source | Support | Effort | Note |
|---|---|---|---|---|---|---|---|---|
| BrowseTheWeb | blocked | 1.7.0.0 | 2020-11-13 | - | [github.com/Mediaportal-Plugin-Team/BrowseTheWeb](https://github.com/Mediaportal-Plugin-Team/BrowseTheWeb) | [thread](https://forum.team-mediaportal.com/threads/browse-the-web-webbrowser.107285) | L | GeckoFX 45 is 32-bit only |
| My Anime 3 | blocked | 3.7.3 | 2020-08-15 | - | [github.com/ShokoAnime/MyAnime3](https://github.com/ShokoAnime/MyAnime3) | [thread](https://forum.team-mediaportal.com/threads/my-anime-3.107475) | L | repository archived, Shoko and TVDB v1 |
| Stocks & Indices (deprecated) | blocked | 1.9.1 | 2019-05-17 | - | - | - | L | deprecated; finance data feeds retired; no source |
| Flash Games | blocked | 1.0.0.8 | 2015-02-07 | - | [code.google.com/archive/p/mp-flashgames/](https://code.google.com/archive/p/mp-flashgames/) | [thread](https://forum.team-mediaportal.com/threads/new-plugin-flash-games-1-0-0-3.125115) | L | Adobe Flash and Unity Web Player discontinued |
| NetflixAlpha | blocked | 0.1.2.3 | 2014-05-28 | - | - | [thread](https://forum.team-mediaportal.com/threads/netflix-plugin-netflixalpha.119145) | L | Netflix API closed; project site gone |
| Google Calendars | blocked | 1.0.12.0 | 2014-01-03 | - | - | - | L | Google Calendar GData API retired; no source |
| MyVideoRedo | blocked | 0.9.0.2 | 2013-08-17 | - | [github.com/bpohvoodoo/MPVideoRedo5](https://github.com/bpohvoodoo/MPVideoRedo5) | - | L | VideoReDo discontinued |
| My Anime 2 | blocked | 2.6.2.4 | 2012-08-07 | - | - | - | L | superseded by My Anime 3 (blocked: Shoko/TVDB v1); no source |
| yrWeather | blocked | 1.3.0.0 | 2012-07-23 | - | - | [thread](https://forum.team-mediaportal.com/threads/yrweather-plugin-1-0-2-0.85925) | L | legacy yr.no place feed retired; no source |
| Pandora MusicBox | blocked | 1.3.3 | 2012-07-20 | - | [code.google.com/archive/p/pandora-musicbox/](https://code.google.com/archive/p/pandora-musicbox/) | - | L | Pandora unofficial API/geo restrictions; Google Code source |
| HeadWeb | blocked | 0.0.1.155 | 2012-06-17 | - | [github.com/pilehave/headweb-mp](https://github.com/pilehave/headweb-mp) | - | L | HeadWeb rental store closed; source pilehave/headweb-mp |
| MyPlexMedia | blocked | 1.5.0 | 2012-05-19 | - | - | - | L | legacy Plex plugin API retired; no source |
| Youtube.Fm | blocked | 0.8.3.305 | 2012-02-10 | - | [code.google.com/archive/p/youtube-fm-for-mediaportal/](https://code.google.com/archive/p/youtube-fm-for-mediaportal/) | - | L | YouTube Data API v2 retired; Google Code archive + GitHub mirrors |
| BBC Weather | blocked | 0.4.1.47 | 2011-11-24 | - | - | - | L | BBC weather data feeds retired; no source |
| Opera Mobile Launcher (Web Browser) | blocked | 0.3 | 2011-10-28 | - | - | - | L | Opera Mobile Emulator discontinued; no source |
| My Netflix | blocked | 1.4.1 | 2011-10-07 | - | - | - | L | Netflix instant-view API/DRM retired; no source |
| Online photos&friends | blocked | 0.4.3.0 | 2010-10-30 | - | [code.google.com/archive/p/social-plugin/](https://code.google.com/archive/p/social-plugin/) | - | L | Hi5/PicasaWeb/Facebook/Flickr endpoints retired; SVN source |
| Videoload Plugin (German only) | blocked | 0.2 | 2010-10-28 | - | - | - | L | Videoload store closed; no source |
| Mein Kinoprgramm | blocked | 1.5.1 | - | - | - | - | L | listing states non-functional; cinema data source gone |
| museMote Server for iPad | blocked | 1.0.0.0 | - | - | - | - | L | iPad remote app discontinued; vendor site gone; no source |
| Netflix Wrapper | blocked | 1.0.0.1 | - | - | [github.com/sytone/MediaPortalNetflixWrapper](https://github.com/sytone/MediaPortalNetflixWrapper) | [thread](https://forum.team-mediaportal.com/threads/new-plugin-netflix-wrapper.125254) | L | Netflix HTML/DRM path gone; sytone/MediaPortalNetflixWrapper |
| OnDemand | blocked | 0.0.0.1 | - | - | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/OnDemand/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/OnDemand/) | - | L | requires Silverlight; UK catch-up DRM; SVN source |
| TV Server Thumbnailer Script | blocked | 2012.10.28 | - | - | - | [thread](https://forum.team-mediaportal.com/threads/tv-thumbnailer-custom-rec-tv-thumbs-better-h264-support.113415) | L | TheTVDB v1 retired; script only; no source |

### 7.3 Blocked by 32-bit native code

| Plugin | 1.39 compatibility | Version | Last change | Last change before 1.39 | Source | Support | Effort | Note |
|---|---|---|---|---|---|---|---|---|
| mvCentral | blocked | 1.0.3.432 | 2023-05-25 | - | [github.com/trevornicholls/mvcentral](https://github.com/trevornicholls/mvcentral) | - | L | ships an x86 MediaInfo |
| CECRemote | blocked | 0.9.7 | 2016-02-28 | - | [github.com/tuomas-k/CECRemote](https://github.com/tuomas-k/CECRemote) | [thread](https://forum.team-mediaportal.com/threads/cecremote-control-mediaportal-using-your-tvs-remote.114029) | L | libcec and LibCecSharp x86 |
| Burner | blocked | 1.1.0.22 | 2011-09-17 | - | [svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Burner/](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Burner/) | - | L | madlldlib, MediaInfo and Cygwin DLLs in-process |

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
