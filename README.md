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
| **build open** | compiles against 1.39, runtime test open |
| **portable S / M** | source available; effort estimate up to 2 / 3-10 person-days |
| **blocked (L)** | not portable as-is: missing source, dead service or native x86 code; notes give the missing piece |

Dates are ISO `YYYY-MM-DD`; tables are sorted by **Last change** (newest first). **Last change** is the latest dated change: the 1.39 release for `1.39 (c)` rows, otherwise the repository entry or source repository (GitHub release/commit dates re-read 2026-12-15). **Version** uses `old → new` where the 1.39 port changed the version. **Change before 1.39** is the date of the repository entry before the 1.39 version; `-` if the row has no new version or the date is unknown/identical. **Code**: `yes` links to the verified source tree (hover shows the URL), `no` means no public source was found. Notes list missing pieces, blockers and open work.

## 1. Skins — all 42 entries of the repository

| Skin | 1.39 | Version | Last change | Change before 1.39 | Code | Author / Support | Newest in forum |
|---|---|---|---|---|---|---|---|
| Ares | 1.39 (c) | 1.0.11.0 → 1.4.0.999 | 2026-12-15 | 2023-05-16 | [yes](https://github.com/gheitmann/Ares) | wizard123 · [forum](https://forum.team-mediaportal.com/forums/ares-skin-feedback.716/) | - |
| Mustayaluca | 1.39 (c) | 0.6.2.0 → 0.6.3.0 | 2026-12-15 | 2014-01-12 | [yes](https://github.com/gheitmann/Mustayaluca) | dlarge500 · [forum](https://forum.team-mediaportal.com/forums/mustayaluca.665/) | 2021-08-24 Mustayaluca 0.6.2.0 Final... |
| aMPed | 1.39 (c) | 3.6.3 → 4.1.0 (1080p) | 2026-12-14 | 2015-01-03 | [yes](https://github.com/gheitmann/aMPed) | CyberSimian · [forum](https://forum.team-mediaportal.com/forums/amped.495/) | 2025-04-06 Fixes for Amped |
| Avallanche | 1.39 (c) | 1.6.0.9 → 1.6.1.0 | 2026-12-14 | 2014-11-02 | [yes](https://github.com/gheitmann/Avallanche) | sweborn · [thread](https://forum.team-mediaportal.com/threads/avallanche-a-skin-based-on-avalon.119852) | 2023-01-01 AvallancheAddict (an Aval... |
| Avalon Skin | 1.39 (c) | 1.5.2.0 → 1.5.3.0 | 2026-12-14 | 2015-01-01 | [yes](https://github.com/gheitmann/Avalon) | dlarge500 · [forum](https://forum.team-mediaportal.com/forums/avalon.553/) | 2019-01-28 Avalon 1.5.2.0 ***01-01-1... |
| StreamedMP | 1.39 (c) | 3.2.1.0 → 3.2.3 | 2026-12-14 | 2017-11-04 | [yes](https://github.com/gheitmann/StreamedMP) | ltfearme · [forum](https://forum.team-mediaportal.com/forums/streamedmp.301/) | 2025-10-23 StreamedMP MP x64 support |
| Titan Extended | 1.39 (c) | 5.0.1.5 → 5.0.1.6 | 2026-12-14 | 2024-03-26 | [yes](https://github.com/gheitmann/TitanExtended) | ncoH · [forum](https://forum.team-mediaportal.com/forums/titan-skin-feedback.644/) | - |
| Xtreme | 1.39 (c) | 1.9.0.0 → 1.9.1 | 2026-12-14 | 2025-07-07 | [yes](https://github.com/gheitmann/Xtreme) | marduk65 · [thread](https://forum.team-mediaportal.com/threads/themes-mods-addons-for-skin-xtreme.112445) | 2025-07-07 Skin Xtreme (Widescreen 1... |
| Apollo | 1.39 (c) | 1.1.0.0 → 1.2.0 | 2026-12-12 | 2016-03-15 | [yes](https://github.com/gheitmann/Apollo) | wizard123 · [thread](https://forum.team-mediaportal.com/threads/apollo-for-mediaportal-1.130802) | 2022-11-30 Mods |
| MayaHD | 1.39 (c) | 1.8.0.0 | 2026-12-12 | 2014-10-09 | [yes](https://github.com/gheitmann/MayaHD) | dlarge500 · [thread](https://forum.team-mediaportal.com/threads/mayahd-1-2-0-0-final-17-07-2012-for-mp-1-2-x.109472/#post-883456) | 2024-11-14 MayaHD 1.6.0.0 stable ***... |
| TITANIUS | 1.39 (c) | 1.7.0.0 → 1.8.0.x | 2026-12-11 | 2015-07-18 | [yes](https://github.com/gheitmann/Titanius) | powermarcel10 · [forum](https://forum.team-mediaportal.com/forums/titanius.674/) | 2018-04-07 Homescreen tile labels ar... |
| PureVisionHD 1080 | not tested | 12.6 | 2026-11-28 | - | [yes](https://github.com/Mediaportal-Plugin-Team/PureVisionHD) | catavolt · [thread](https://forum.team-mediaportal.com/threads/purevisionhd-16-9.28714) | 2026-11-28 PureVisionHD 1080 |
| PureVisionHD Xmas Edition | not tested | 12.6 | 2026-11-28 | - | [yes](https://github.com/Mediaportal-Plugin-Team/PureVisionHD) | catavolt · [thread](https://forum.team-mediaportal.com/threads/purevisionhd-1080.28714) | 2026-11-28 PureVisionHD 1080 |
| DefaultWide HD | core | 1.4 | 2026-07-18 | - | [yes](https://github.com/Mediaportal-Plugin-Team/DefaultWideHD) | catavolt · [thread](https://forum.team-mediaportal.com/threads/defaultwide-hd.128001) | - |
| LCARS | author maintained | 11.5 | 2023-11-18 | - | no | catavolt · [thread](https://forum.team-mediaportal.com/threads/lcars-wide-16-9.33815) | - |
| Xtreme eXtension Pack | not tested | 1.3.0.0 | 2018-04-10 | - | [yes](https://github.com/gheitmann/Xtreme) | marduk65 · [forum](https://forum.team-mediaportal.com/forums/xtreme.687/) | 2025-07-07 Skin Xtreme (Widescreen 1... |
| StreamedMP MOD | not tested | 3.1.0.3495 | 2016-02-29 | - | [yes](https://github.com/gheitmann/StreamedMP) | m3rcury · [thread](https://forum.team-mediaportal.com/threads/mod-movingpictures-tvseries-layouts.86305) | 2025-10-23 StreamedMP MP x64 support |
| Athena | not tested | 1.1.0.0 | 2014-06-03 | - | no | wizard123 · [forum](https://forum.team-mediaportal.com/forums/athena.672/) | 2015-05-13 General Talk |
| Frames | not tested | 1.4.2 | 2013-11-17 | - | no | Lbr_Lion · [forum](https://forum.team-mediaportal.com/forums/frames.640/) | 2021-03-05 Frames for MediaPortal 1.... |
| StreamedMP HD Theme | not tested | - | 2013-03-24 | - | [yes](https://github.com/gheitmann/StreamedMP) | m3rcury · [thread](https://forum.team-mediaportal.com/threads/theme-streamedmp-hd.114964) | 2025-10-23 StreamedMP MP x64 support |
| PureVisionHD | not tested | 5.2 | 2012-07-10 | - | [yes](https://github.com/Mediaportal-Plugin-Team/PureVisionHD) | catavolt · [forum](https://forum.team-mediaportal.com/forums/purevision.258/) | 2026-11-28 PureVisionHD 1080 |
| Reflex Skin | not tested | 0.0.0.161 | 2012-06-17 | - | no | pilehave · [thread](https://forum.team-mediaportal.com/threads/skin-preview-reflex.107951) | - |
| PureVisionHD Horizon | not tested | 5.2 | 2012-03-18 | - | [yes](https://github.com/Mediaportal-Plugin-Team/PureVisionHD) | catavolt · [forum](https://forum.team-mediaportal.com/forums/purevision.258/) | 2026-11-28 PureVisionHD 1080 |
| PureVisionHD Metro | not tested | 5.1.1 | 2012-01-25 | - | [yes](https://github.com/Mediaportal-Plugin-Team/PureVisionHD) | catavolt · [forum](https://forum.team-mediaportal.com/forums/purevision.258/) | 2026-11-28 PureVisionHD 1080 |
| PureVision | not tested | 5.1 | 2012-01-24 | - | [yes](https://github.com/Mediaportal-Plugin-Team/PureVisionHD) | catavolt · [forum](https://forum.team-mediaportal.com/forums/purevision.258/) | 2026-11-28 PureVisionHD 1080 |
| PureVisionHD Blue | not tested | 5.1 | 2012-01-24 | - | [yes](https://github.com/Mediaportal-Plugin-Team/PureVisionHD) | catavolt · [forum](https://forum.team-mediaportal.com/forums/purevision.258/) | 2026-11-28 PureVisionHD 1080 |
| Black Glass | not tested | 2.8.1 | 2012-01-01 | - | [yes](https://github.com/Mediaportal-Plugin-Team/BlackGlass) | Tgx · [forum](https://forum.team-mediaportal.com/forums/black-glass.456/) | 2016-01-30 TV Series new/unwatched o... |
| Black Glass HD | not tested | 2.8.1 | 2012-01-01 | - | [yes](https://github.com/Mediaportal-Plugin-Team/BlackGlass) | Tgx · [forum](https://forum.team-mediaportal.com/forums/black-glass.456/) | 2016-01-30 TV Series new/unwatched o... |
| Black Glass Nova | not tested | 1.5.0 | 2011-12-23 | - | [yes](https://github.com/Mediaportal-Plugin-Team/BlackGlass) | Tgx · [forum](https://forum.team-mediaportal.com/forums/black-glass.456/) | 2016-01-30 TV Series new/unwatched o... |
| Xmas AddOn for Default wide skin | not tested | 2011 | 2011-12-22 | - | no | ysmp · [forum](https://forum.team-mediaportal.com/forums/default-skins-feedback.541/) | - |
| Xmas AddOn for Defaut (4x3) skin | not tested | 2011 | 2011-12-13 | - | no | ysmp · [forum](https://forum.team-mediaportal.com/forums/default-skins-feedback.541/) | - |
| Fidelity Skin | not tested | 1.4.0.0 | 2011-10-06 | - | no | Harley · [forum](https://forum.team-mediaportal.com/forums/fidelity.527/) | 2013-04-03 Fidelity version 1.5 (Uno... |
| Weather Backdrops for BleazleWide V8.1 | not tested | 1 | 2010-11-01 | - | no | Bleazle · [forum](https://forum.team-mediaportal.com/forums/bleazle.311/) | 2015-02-20 BleazleWide V8.1.1.0 for ... |
| Black & White 1080 | not tested | 1.6 | 2010-10-30 | - | no | aj1405 · [forum](https://forum.team-mediaportal.com/forums/black-white-1080p.286/) | 2013-08-13 Black &amp; White 1080 v1.6 |
| BleazleWide 8.1.1.0 | not tested | 8.1.1.0 | 2010-10-30 | - | no | Bleazle · [forum](https://forum.team-mediaportal.com/forums/bleazle.311/) | 2015-02-20 BleazleWide V8.1.1.0 for ... |
| Maya Skin | not tested | 1.0 | 2010-10-30 | - | no | dlarge500 · [forum](https://forum.team-mediaportal.com/forums/maya.520/) | 2024-11-14 MayaHD 1.6.0.0 stable ***... |
| Xface Skin | not tested | 1.9 | 2010-10-30 | - | no | Harley · [forum](https://forum.team-mediaportal.com/forums/xface.251/) | 2012-07-24 Xface Version 1.9 ready f... |
| CLR | not tested | 1.1 | 2010-10-25 | - | no | cul8er · [forum](https://forum.team-mediaportal.com/forums/mediaportal-1-skins.50/) | - |
| Black Glass Nova HD | not tested | 1.5.0 | - | - | [yes](https://github.com/Mediaportal-Plugin-Team/BlackGlass) | Tgx · [forum](https://forum.team-mediaportal.com/forums/black-glass.456/) | 2016-01-30 TV Series new/unwatched o... |
| Four2Three | not tested | 1.0 | - | - | no | catavolt · [thread](https://forum.team-mediaportal.com/threads/support-thread-for-four2three.132766/#post-1161491) | - |
| Original Weather Logo(s)Pack | not tested | 1.0.0.0 | - | - | no | RicDigital · [forum](https://forum.team-mediaportal.com/forums/mediaportal-1-skins.50/) | - |
| X-Factor | not tested | - | - | - | no | cul8er · [forum](https://forum.team-mediaportal.com/forums/x-factor.316/) | 2014-06-12 x-factor 2 modification |

## 2. Plugins running on MediaPortal 1.39

| Plugin | 1.39 | Version | Last change | Change before 1.39 | Code | Support | Note |
|---|---|---|---|---|---|---|---|
| Ares | 1.39 (c) | 1.4.0.999 | 2026-12-15 | - | [yes](https://github.com/gheitmann/Ares) | - | skin+AresPlugin (fonts/textures/paths fixed), x86 and x64 verified |
| AtmoLight | 1.39 (c) | 1.18.6.0 → 1.18.6.999 | 2026-12-15 | 2016-09-21 | [yes](https://github.com/gheitmann/AtmoLight) | [thread](https://forum.team-mediaportal.com/threads/atmolight-1-15-1-0-2015-01-12.125633) | AnyCPU + Core 3.0.1.0: SharpDX.Direct3D9 frame capture replaces Managed DirectX/SlimDX and native AtmoDXUtil.dll; x64+x86 client loads and starts (AtmoLight 1.18.6.999, Core 3.0.1.0, API receiver started); capture path needs playback/LED target; MPE1 |
| Clickfinder ProgramGuide | 1.39 (c) | 1.0.6.0 → 1.6.4.999 | 2026-12-15 | 2012-10-18 | [yes](https://github.com/gheitmann/ClickfinderProgramGuide) | [thread](https://forum.team-mediaportal.com/threads/clickfinder-programguide-1-0-0-0-beta.108586/#post-872542) | AnyCPU VB port of 1.6.4.0; old Jet code was dead upstream, no native 32-bit dependency; x64/x86 client load verified; needs TV Movie EPG Import++ data (TvMovieProgram table) for guide entries; MPE1, optional legacy skins |
| EPG Cleaner & Schedule Repair | 1.39 (c) | 1.0.2.0 → 1.0.3.999 | 2026-12-15 | 2016-05-20 | [yes](https://github.com/gheitmann/EpgCleaner) | [thread](https://forum.team-mediaportal.com/threads/plugin-epg-cleaner-schedule-repair.133416) | clean-room rebuild (CompatibleVersion attribute added); verified in the real TV Server 1.39 x64: loads, starts (event hook), clean stop |
| HTPCInfo | 1.39 (c) | 1.14.1 → 2.0.9 | 2026-12-15 | 2016-02-20 | [yes](https://github.com/gheitmann/HTPCInfo) | - | all 64 strings in 12 languages: 1.x templates plus completed/missing translations incl. rewritten Greek, MediaPortal gui/language selection; x64 verified en/de/fr/el |
| MP-TVSeries | 1.39 (c) | 4.3.6.0 → 4.5.1.999 | 2026-12-15 | 2020-01-24 | [yes](https://github.com/gheitmann/MP-TVSeries) | - | port of master 4.5.1.764, x86 and x64 verified |
| MyPrograms | 1.39 (c) | 1.0.1.0 → 1.0.1.999 | 2026-12-15 | - | [yes](https://github.com/gheitmann/MyPrograms) | - | port of 1.0.1.0; Common.GUIPlugins, SharpDX, x86 and x64 verified |
| NetworkDriveReconnector | 1.39 (c) | 0.5 → 0.5.999 | 2026-12-15 | 2012-01-07 | [yes](https://github.com/gheitmann/NetworkDriveReconnector) | - | clean-room rebuild (WNetAddConnection2, setup dialog), x86 and x64 verified |
| RadioTime | 1.39 (c) | 1.2.5.82 → 0.7.0.999 | 2026-12-15 | 2014-09-04 | [yes](https://github.com/gheitmann/RadioTime) | - | port of 0.7.0.0 (CompatibleVersion, BASS ns), x86 and x64 verified; upstream source andrewjswan/mediaportal-tunein |
| SubCentral | 1.39 (c) | 1.2.7.999 | 2026-12-15 | 2023-06-24 | [yes](https://github.com/gheitmann/SubCentral) | - | SubtitleDownloader 3.1.4, NLog merge, x86 and x64 verified |
| Subtitle Downloader | 1.39 (c) | 3.2.0 → 3.2.0.999 | 2026-12-15 | 2025-07-04 | [yes](https://github.com/gheitmann/SubtitleDownloader) | [thread](https://forum.team-mediaportal.com/threads/subtitledownloader.71651) | net40 AnyCPU merged DLL, upstream extension id: x64+x86 runtime test - factory lists 5 providers, TvSubtitles episode search + SaveSubtitle downloads .srt 21 KB; Subdl/OpenSubtitles 403, Podnapisi DNS dead, MovieSubtitles site error (external); MPE1 |
| Update Control | 1.39 (c) | 1.9.1 → 1.9.1.999 | 2026-12-15 | 2016-02-20 | [yes](https://github.com/gheitmann/UpdateControl) | - | clean-room rebuild (Windows Update Agent query, skin properties), x86 and x64 verified |
| World Weather | 1.39 (c) | 1.9.1 → 1.3.1.999 | 2026-12-15 | 2016-02-20 | [yes](https://github.com/gheitmann/WorldWeather) | - | clean-room successor World Weather (SharpDX) 1.3.1.999 (Open-Meteo default, optional OpenWeatherMap with own API key; window 7977; forecast incl. hourly trend icons, images, feeds, astronomy, calendar, 5-year history incl. hourly pressure/humidity, charts dark/light, en/de); x86/x64 verified |
| Audio Switcher | 1.39 (c) | 1.1.3.5 | 2026-12-14 | 2016-10-29 | [yes](https://github.com/gheitmann/AudioSwitcher) | [thread](https://forum.team-mediaportal.com/threads/audio-switcher-easily-change-audio-device-via-context-menu-using-remote-key.134209) | ships its two AudioApi assemblies |
| Fanart Handler | 1.39 (c) | 4.0.2.260 → 4.0.5.999 | 2026-12-14 | 2018-02-24 | [yes](https://github.com/gheitmann/FanartHandler) | - | upstream source andrewjswan/mediaportal-fanart-handler |
| IMDb+ | 1.39 (c) | 2.1.0.291 → 2.1.0.581 | 2026-12-14 | 2020-01-21 | [yes](https://github.com/gheitmann/IMDbPlus) | - | needs Moving Pictures |
| Latest Media Handler | 1.39 (c) | 2.3.0.65 → 2.5.0.2026 | 2026-12-14 | 2018-02-28 | [yes](https://github.com/gheitmann/LatestMediaHandler) | - | upstream source andrewjswan/mediaportal-latest-media-handler |
| Moving Pictures | 1.39 (c) | 1.8.4.1 → 1.9.0.1 | 2026-12-14 | 2020-01-25 | [yes](https://github.com/gheitmann/MovingPictures) | - | upstream master, loads in x86 and x64 |
| My Lyrics | 1.39 (c) | 1.8.0 → 2.2.2.311 | 2026-12-14 | 2024-10-27 | [yes](https://github.com/gheitmann/MyLyrics) | - | x86 and x64 verified |
| MyMenu | 1.39 (c) | 1.5.0 → 1.5.0.0 | 2026-12-14 | 2013-12-27 | [yes](https://github.com/gheitmann/MyMenu) | - | - |
| MyShares | 1.39 (c) | 0.1.1.0 | 2026-12-14 | 2011-10-15 | [yes](https://github.com/gheitmann/MyShares) | - | - |
| MySleepTimer | 1.39 (c) | 2.0.3.0 | 2026-12-14 | 2015-01-28 | [yes](https://github.com/gheitmann/MySleepTimer) | [thread](https://forum.team-mediaportal.com/threads/mysleeptimer.47353) | - |
| Trailers | 1.39 (c) | 1.3.0.1 → 1.3.5.126 | 2026-12-14 | 2020-02-23 | [yes](https://github.com/gheitmann/Trailers) | [thread](https://forum.team-mediaportal.com/threads/new-trailers-plugin.122644) | needs OnlineVideos |
| Trakt | 1.39 (c) | 6.0.3.0 → 6.0.7.999 | 2026-12-14 | 2020-01-04 | [yes](https://github.com/gheitmann/Trakt) | - | based on 6.0.7.466, loads in x86 and x64 |
| Video Background Auto Switcher | 1.39 (c) | 1.0.5.1 | 2026-12-14 | - | [yes](https://github.com/gheitmann/VideoBackgroundAutoSwitcher) | - | - |
| WifiRemote | 1.39 (c) | 0.8.5.1 → 0.8.5.2026 | 2026-12-14 | 2024-01-30 | [yes](https://github.com/gheitmann/WifiRemote) | - | upstream source andrewjswan/WifiRemote |
| GUIWikipedia | 1.39 (c) | 1.39.0.6 | 2026-12-10 | - | [yes](https://github.com/gheitmann/GUIWikipedia) | - | own port |
| MailTip | 1.39 (c) | 1.4.1 → 2.1.0 | 2026-12-10 | 2016-02-20 | [yes](https://github.com/gheitmann/MailTip) | [thread](https://forum.team-mediaportal.com/threads/mailtip-plugin-v0-3-13-for-mediaportal-1-3-0-and-higher.123070) | own port |
| MediaTip | 1.39 (c) | 1.9.1 → 2.1.0 | 2026-12-10 | 2016-02-20 | [yes](https://github.com/gheitmann/MediaTip) | - | own port |
| ShowTimes | 1.39 (c) | 3.4.3 → 1.5.5 | 2026-12-10 | 2020-03-25 | [yes](https://github.com/gheitmann/ShowTimes) | [thread](https://forum.team-mediaportal.com/threads/showtimes-plugin-suite-v3-4-3-2017-01-09.85266) | own port |
| World News | 1.39 (c) | 1.3.1 → 2.1.0 | 2026-12-10 | 2016-02-20 | [yes](https://github.com/gheitmann/WorldNews) | [thread](https://forum.team-mediaportal.com/threads/worldnews-plugin-v0-9-0-for-mediaportal-1-6-0-and-higher.127765) | - |
| World Places | 1.39 (c) | 1.1.1 → 2.1.5 | 2026-12-10 | 2016-02-20 | [yes](https://github.com/gheitmann/WorldPlaces) | [thread](https://forum.team-mediaportal.com/threads/worldplaces-plugin-v0-5-0-for-mediaportal-1-6-0-and-higher.130597) | webcam source is dead |
| APOD | 1.39 (c) | 1.0.5.4 → 1.0.7.0 | 2026-12-06 | 2013-07-17 | [yes](https://github.com/gheitmann/APODPlugin) | [thread](https://forum.team-mediaportal.com/threads/apod-astronomy-picture-of-the-day-plugin.117456) | own port |
| Bing Image | 1.39 (c) | 1.4.1 → 1.0.4 | 2026-12-06 | 2016-02-20 | [yes](https://github.com/gheitmann/BingImage) | [thread](https://forum.team-mediaportal.com/threads/bing-image-plugin-v0-1-6-for-mediaportal-1-6-0-and-higher.126227) | own port |
| Power Control | 1.39 (c) | 1.9.1 → 1.0.1 | 2026-12-06 | 2016-02-20 | [yes](https://github.com/gheitmann/PowerControl) | - | own port |
| Screen Control | 1.39 (c) | 1.9.1 → 1.0.2 | 2026-12-06 | 2016-02-20 | [yes](https://github.com/gheitmann/ScreenControl) | - | own port |
| Sleep Control | 1.39 (c) | 1.9.1 → 1.0.1 | 2026-12-06 | 2016-02-20 | [yes](https://github.com/gheitmann/SleepControl) | - | own port |
| VoiceMemo | 1.39 (c) | 1.9.1 → 1.0.1 | 2026-12-06 | 2016-02-20 | [yes](https://github.com/gheitmann/VoiceMemo) | [thread](https://forum.team-mediaportal.com/threads/voicememo-plugin-v1-0-0-for-mediaportal-1-2-0-and-higher.98560) | - |
| Volume Control | 1.39 (c) | 1.9.1 → 1.0.1 | 2026-12-06 | 2016-02-20 | [yes](https://github.com/gheitmann/VolumeControl) | - | - |
| World Clock | 1.39 (c) | 1.9.1 → 2.0.0 | 2026-12-06 | 2016-02-20 | [yes](https://github.com/gheitmann/WorldClock) | - | clean-room rebuild |
| MyTorrents | 1.39 (c) | 0.70 → 1.1.0.0 | 2026-11-25 | - | [yes](https://github.com/Mediaportal-Plugin-Team/mp-mytorrents) | [thread](https://forum.team-mediaportal.com/threads/mytorrents-0-70-stable-updated-13-10-2012.56482) | DLL / 1.3.81.0 package: builds x64 AnyCPU; window 5678 opens and renders (not connected) in x64; release gheitmann/MyTorrents v1.3.81.0 (MPE1 1,723,773 B + SHA256) passes preflight and client smoke; configured torrent backend open |
| OnlineVideos | 1.39 (c) | 2.9.2.0 → 2.9.2 | 2026-11-25 | 2026-09-21 | [yes](https://github.com/MediaPortal/mp-onlinevideos2) | - | required by Trailers |
| LogoManager | 1.39 (c) | 1.0.0.3 → - | 2026-10-16 | 2022-11-27 | [yes](https://github.com/gheitmann/logomanager-php) | [thread](https://forum.team-mediaportal.com/threads/logomanager-0-0-0-4-23-12-2013.119376) | own port |
| Extensions | 1.39 (c) | 1.2.2.199 → 1.5.0.43 | 2026-07-16 | 2014-04-28 | [yes](https://github.com/Mediaportal-Plugin-Team/mpei-plugin) | - | MPEI 1.6.0.8 |
| TV-Movie EPG Import++ | 1.39 (c) | 1.7.0.84 | 2025-08-08 | 2012-11-13 | [yes](https://github.com/Mediaportal-Plugin-Team/TV-Movie-EPG-Import-PP) | - | official v1.7.0.84 (x86/x64, Aug 2025): verified in the real TV Server 1.39 x64: loads, starts (started all; enrichEPG 1.6.4.1), clean stop |
| BackupSettings | 1.39 (c) | 1.2.2.13 → 1.3.0.999 | 2025-05-06 | 2014-10-12 | [yes](https://github.com/Mediaportal-Plugin-Team/BackupSettings) | - | rebuilt all four projects (MP plugin, MP exe, TV plugin, RestartSetupTV) for 1.39; CompatibleVersion 1.39.0.0; clean MPE1 1,134,278 B with MP/TV payloads and PDF docs; TV plugin loads in x64 probe (13 types, 0 errors); MP process plugin starts in x64 client; release gheitmann/BackupSettings v1.3.0.999 passes preflight and smoke |
| Global Music Search | 1.39 (c) | 2.0.0.74 → 2.1.0.12 | 2025-05-02 | 2014-02-19 | [yes](https://github.com/Mediaportal-Plugin-Team/global-music-search) | [thread](https://forum.team-mediaportal.com/threads/global-music-search-v1-8-0-2013-05-12.24057) | official release, loads in x86 and x64 |
| TVServerKodi | 1.39 (c) | 1.25.0.143 | 2025-04-30 | - | [yes](https://github.com/Mediaportal-Plugin-Team/TVServerKodi) | - | official v1.25.0.143 (x86/x64): verified in the real TV Server 1.39 x64: loads, starts (Start listening on port 9596), clean stop |
| InfoService | 1.39 (c) | 1.8.5 → 1.9.0.81 | 2025-03-20 | 2023-05-16 | [yes](https://github.com/Mediaportal-Plugin-Team/InfoService) | - | official release, loads in x86 and x64 |
| Schedules Direct | 1.39 (c) | 1.11.0 → 1.13.0.41 | 2025-03-20 | 2015-04-05 | [yes](https://github.com/Mediaportal-Plugin-Team/mediaportal-schedulesdirect) | - | official v1.13.0.41 / plugin 1.11.0.2: verified in the real TV Server 1.39 x64: loads, starts (creates its settings rows), clean stop; live guide download untested (no account) |
| ComSkip Monitored | 1.39 (c) | 1.0.2.999 | 2025-02-28 | 2013-08-19 | [yes](https://github.com/erikkaashoek/Comskip) | [thread](https://forum.team-mediaportal.com/threads/comskipmonitored-tvserver-plugin.107127) | clean-room rebuild (baseline skips old recordings, missing-exe log throttled, CompatibleVersion); verified in the real TV Server 1.39 x64: loads, starts, clean stop |
| MPSync | 1.39 (c) | 1.0.0.24 → 1.0.5.999 | 2024-12-20 | 2024-04-17 | [yes](https://github.com/Mediaportal-Plugin-Team/MPSync) | [thread](https://forum.team-mediaportal.com/threads/plugin-mpsync-mediaportal-synchronization.117417/#post-975411) | VB.NET process plugin rebuilt for 1.39; clean MPE1 2,128,726 B with MPSync.dll, System.Data.SQLite, MPSync_DirectoryEnumerator, x86/x64 SQLite.Interop and x64 launcher (6 files); process starts in x64 test client; release gheitmann/MPSync v1.0.5.999 passes preflight and client smoke; forum reports x86/x64 |
| MyVideo Importer | 1.39 (c) | 1.0.1.9 → 1.0.1.999 | 2024-03-19 | 2020-05-09 | [yes](https://github.com/andrewjswan/mediaportal-myvideo-importer) | - | DLL / 1.2.0.0 package: AnyCPU build; window 99555 opens and renders in x64 (Titan skin); release gheitmann/MyVideoImporter v1.2.0.0 (MPE1 809,145 B + SHA256) passes preflight and window-plugin smoke |
| Spectrum Analyzer | 1.39 (c) | 2.0.0.10 → 2.0.0.999 | 2024-03-19 | - | [yes](https://github.com/andrewjswan/mediaportal.spectrum.analyzer) | - | AnyCPU build; process plugin loads and starts in x64 and x86; release gheitmann/SpectrumAnalyzer v2.0.0.999 (MPE1 + SHA256) passes preflight and client smoke |
| MovPicNFO | 1.39 (c) | 1.6.0.0 → 1.6.0.999 | 2019-03-21 | 2013-12-31 | [yes](https://github.com/Scrounger/movpicnfo) | [thread](https://forum.team-mediaportal.com/threads/movpicnfo-v-1-0-1-1.108725) | x86, standalone tool, needs admin, build and start verified on 1.39 |
| My Films | 1.39 (c) | 6.1.2.999 | 2017-10-08 | 2015-10-25 | [yes](https://github.com/GuzziMP/my-films) | - | NLog 1.0, MediaInfoWrapper, WScript.Shell late binding, x86 and x64 verified |
| TsBufferExtractor | 1.39 (c) | 0.6.2.0 → 0.6.2.999 | 2017-05-27 | - | [yes](https://github.com/regeszter/TsBufferExtractor) | [thread](https://forum.team-mediaportal.com/threads/tsbufferextractor-plugin-for-tvserver.125776) | verified in the real TV Server 1.39 x64: loads, starts, HTTP channel port 9998 open, clean stop |
| MPCleaner | 1.39 (c) | 1.1.0.22 → 1.1.1 | 2016-09-14 | 2021-10-30 | [yes](https://github.com/m3rcury/MPCleaner) | [thread](https://forum.team-mediaportal.com/threads/mpcleaner-plugin-to-delete-images-from-your-thumbs-folder-that-are-no-longer-in-use.108953) | port of 1.1.0.16, SQLite 1.0.117 refs, x86 and x64 verified |
| TVWishList | 1.39 (c) | 1.4.5.0 → 1.4.6.999 | 2016-02-03 | - | [yes](https://github.com/huha001/TvWishList) | - | client loads in x86/x64; TV Server DLL verified in the real TV Server 1.39 x64; fixed stop hang (pipe Connect(500), AnyCPU) |
| Intelligent Frame Correction | 1.39 (c) | 2.0.4 → 2.0.4.999 | 2015-03-26 | 2013-12-14 | [yes](https://github.com/Marvman/intelligent-frame-correction) | - | DirectX-using entfernt, AnyCPU, x86 and x64 verified |
| mp-transmission | 1.39 (c) | 0.2.2 → 1.0.0.0 | 2015-03-16 | 2013-06-20 | [yes](https://github.com/bushbrother/mp-transmission) | [thread](https://forum.team-mediaportal.com/threads/release-mp-transmission-a-transmission-torrent-plugin.103772) | AnyCPU build; clean MPE1 with Titan skin XMLs and Jayrock/Jayrock.Json dependencies (149,748 B); window 56345 opens and renders Current Torrents/Torrent Stats in x64 Titan client (no daemon configured); release gheitmann/mp-transmission v1.0.0.0 passes preflight and client smoke; old skin shows literal #header.label |
| WatchedSynchronizer | 1.39 (c) | 0.5.4.3 → 0.5.4.4 | 2015-02-07 | 2015-01-28 | [yes](https://github.com/antihero05/WatchedSynchronizer) | [thread](https://forum.team-mediaportal.com/threads/plugin-watchedsyn.129230) | builds AnyCPU after Configuration.exe/MP-TVSeries reference fixes; null-config startup fix; process loads and starts in x64 and x86; release gheitmann/WatchedSynchronizer v0.5.4.4 (MPE1 + SHA256) passes preflight and client smoke; sync target database open |
| mpNZB | 1.39 (c) | 1.5.5 → 1.5.5.999 | 2013-07-08 | - | [yes](https://github.com/Shukuyen/mpNZB) | - | AnyCPU build, destinations fixed, x86 and x64 verified; bundled sites are from 2013 |
| Android Remote | 1.39 (c) | 0.2.4 → 0.2.4.0 | - | 2011-02-04 | [yes](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/AndroidRemote/) | - | SVN AndroidRemote; process plugin AndroidServer starts in x64 and x86; TCP listener verified on 127.0.0.1:8200; stale VLC manifest entries removed; release gheitmann/AndroidRemote v0.2.4.0 (MPE1 32,614 B + SHA256) passes preflight and client smoke |
| Axis Cameras | 1.39 (c) | 1.1.3.0 | - | 2015-02-08 | [yes](https://code.google.com/archive/p/axis-camera-mpplugin/) | - | Google Code archive; builds x64 after removing net40 polyfill, duplicate Common.Utils ref, x86 PlatformTarget and updating MP refs; guarded missing OK dialog lookup (window 2002) that threw NullReferenceException in OnPageLoad; clean MPE1 200,780 B with 7 plugin assemblies, Autofac, System.Windows.Interactivity and Titan skin; window 9548 opens and renders Titan layout with empty camera list (Cameras: 0) in x64 Titan client; release gheitmann/AxisCameras v1.1.3.0 passes preflight and client smoke |
| Connect 4 | 1.39 (c) | 0.4.1 → 0.4.1.0 | - | 2010-10-30 | [yes](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Connect4/) | - | SVN Connect4; 16 missing skin/media/sound assets recovered; duplicate skin control ids and togglebutton->checkbutton fixed (old UpdateButtonStates NRE gone); clean MPE1 with Titan skin assets; window 22031969 opens with 7x6 board and controls in x64 Titan client; release gheitmann/Connect4 v0.4.1.0 (MPE1 53,257 B + SHA256) passes preflight and client smoke |
| FRITZ!Box Manager | 1.39 (c) | 1.0.0.4786 → 1.0.0.0 | - | 2014-04-21 | [yes](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/FritzBox/) | [thread](https://forum.team-mediaportal.com/threads/fritz-box-manager-deutsches-forum.103178) | SVN FritzBox; rebuilt x64 (CompatibleVersion 1.39.0.0); recovered 9 Titan media files; clean MPE1 1,635,267 B (23 files) with Titan skin/language/media; removed bundled Dialogs.dll because MPEMaker hangs on that destination; window 464554871 opens and renders Titan layout in x64 client (no router configured; [missing label] placeholder); release gheitmann/FritzBox v1.0.0.0 passes preflight and smoke |
| Frustration | 1.39 (c) | 0 → 0.3.0.0 | - | 2010-10-26 | [yes](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Frustration/) | - | SVN Frustration; 36 missing skin/media/sound assets recovered; duplicate skin control ids and togglebutton->checkbutton fixed; clean MPE1 with Titan skin assets; window 32647501 opens with Ludo board, dice and controls in x64 Titan client; release gheitmann/Frustration v0.3.0.0 (MPE1 139,386 B + SHA256) passes preflight and client smoke |
| Hexxagon | 1.39 (c) | 0.4.1 → 0.4.1.0 | - | - | [yes](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyHexxagon/) | - | SVN MyHexxagon; 40 missing skin/media/sound files recovered from SVN; duplicate skin control ids fixed; togglebutton -> checkbutton; explicit button control binding; window 1234711 opens with honeycomb board and controls in x64 Titan client; release gheitmann/MyHexxagon v0.4.1.0 (MPE1 352,618 B + SHA256) passes preflight and client smoke |
| ListeningTo | 1.39 (c) | 0.5 → 0.5.0.0 | - | 2011-04-22 | [yes](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/ListeningTo/) | - | SVN source completed; builds x64 AnyCPU; Skype integration late-bound (no interop DLL); ListeningTo.Core packaged for plugin and repeater; release gheitmann/ListeningTo v0.5.0.0 (MPE1 65,821 B + SHA256) passes preflight and client smoke (x64 + x86) |
| MicasaVerde Vera Controller | 1.39 (c) | 1.2.0.1 → 1.1.0.0 | - | 2014-08-18 | [yes](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/VeraControl/) | - | SVN VeraControl; 49 missing skin/media assets recovered; clean MPE1 with Titan skin XMLs and Media/Vera textures (54 files, 2,628,574 B); window 1972 opens and renders Vera Control layout, section selector, Scenes panel and status area in x64 Titan client (Unable to connect without a configured Vera controller); release gheitmann/VeraControl v1.1.0.0 passes preflight and client smoke |
| MultiShortcut | 1.39 (c) | 2.7.0.0 | - | - | [yes](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MultiShortcut/) | - | ISetupForm cast fix, x86 and x64 verified |
| Music Rating Updater | 1.39 (c) | 1.0.1 → 1.0.1.0 | - | 2011-09-21 | [yes](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MusicRatingUpdater/) | - | SVN MusicRatingUpdater; process plugin loads and starts in x64 and x86; release gheitmann/MusicRatingUpdater v1.0.1.0 (MPE1 10,104 B + SHA256) passes preflight and client smoke |
| MusicBrainzRating | 1.39 (c) | 1.1 → 1.2.0.0 | - | 2011-04-22 | [yes](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MusicBrainzRating/) | - | SVN MusicBrainzRating; process plugin loads and starts in x64 and x86; release gheitmann/MusicBrainzRating v1.2.0.0 (MPE1 13,701 B + SHA256) passes preflight and client smoke |
| MusicInfoHandler | 1.39 (c) | 3.0 → 2.0.0.4 | - | 2014-09-26 | [yes](https://code.google.com/archive/p/musicinfohandler/) | [thread](https://forum.team-mediaportal.com/threads/musicinfo-handler.127760) | Google Code archive; process + GUI projects build for 1.39 (added Common.GUIPlugins reference, replaced removed Allmusic scraper HTML methods with GetAlbumUrl/WebClient, GUI CompatibleVersion 1.39.0.0); clean MPE1 18,394 B (3 files: process DLL, GUI DLL, Titan skin); window 1599 opens and renders Missing Artists / Missing Album Artists / Missing Albums in x64 Titan client; release gheitmann/MusicInfoHandler v2.0.0.4 passes preflight and smoke |
| My Emulators | 1.39 (c) | 3.3 → 0.2.0.0 | - | - | [yes](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyEmulators/) | - | SVN source; migrated GUIFacadeControl View/ViewMode to CurrentLayout/Layout; window ID moved 5678 -> 50910 (conflict with MyTorrents); guarded missing OK dialog lookup (window 2002) that threw NullReferenceException in OnPageLoad; clean MPE1 24,400 B with Titan skin file; window 50910 opens and renders My Emulators layout (empty list) in x64 Titan client; release gheitmann/MyEmulators v0.2.0.0 passes preflight and smoke |
| My MPlayer | 1.39 (c) | 1.1.0 → 1.0.1.0 | - | - | [yes](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyMPlayer/) | - | rebuilt ExternalOSDLibrary, MPlayer_GUIPlugin and MPlayer_ExtPlayer for 1.39; fixed ambiguous Action aliases and IPlayer.Dispose override; new Titan skin XML for window 9533 (buttons 2/3/5/6/7, facade 50); hand-built MPE1 89,606 B (10 files) because MPEMaker hangs on MPlayer_GUIPlugin.dll; window 9533 opens and renders share category list in x64 Titan client; release gheitmann/MyMPlayer v1.0.1.0 passes preflight and smoke; playback/MPlayer exe not tested |
| my TvNiveauChecker | 1.39 (c) | 0.8.4.5 | - | - | [yes](https://code.google.com/archive/p/mytvniveauchecker/) | [thread](https://forum.team-mediaportal.com/threads/my-tvniveauchecker.123244) | Google Code archive; VB process plugin starts in x64 and x86; clean package manifest built (plugin, language, Titan/DefaultWide/Default skin assets); release gheitmann/myTvNiveauChecker v0.8.4.5 (MPE1 102,057 B + SHA256) passes preflight and client smoke |
| MyAlarm | 1.39 (c) | 2.9.3.3668 → 3.0.0.0 | - | 2010-10-28 | [yes](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyAlarm/) | - | builds x64 AnyCPU; window/detail IDs moved 5000/5001 -> 50900/50901 (1.39 reserves 5000 for WINDOW_PICTURE_EXIF); window opens in x64 test client (GUIAlarm init); release gheitmann/MyAlarm v3.0.0.0 (MPE1 48,085 B + SHA256) passes preflight and smoke |
| MyPipes | 1.39 (c) | 0.1.0.0 → 0.1.0.2 | - | 2010-10-31 | [yes](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyPipes/) | - | SVN MyPipes; 83 missing skin/texture/sound assets recovered; clean MPE1 with Titan skin assets (44 files); window 426144 opens and renders 3x2 pipe board, tiles, cursor and status panel in x64 Titan client; release gheitmann/MyPipes v0.1.0.2 (MPE1 732,457 B + SHA256) passes preflight and client smoke |
| One Button Music | 1.39 (c) | 2.0.2 → 2.0.2.0 | - | 2011-11-28 | [yes](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/OneButtonMusic/) | - | SVN OneButtonMusic; process plugin loads and starts in x64 and x86; release gheitmann/OneButtonMusic v2.0.2.0 (MPE1 20,818 B + SHA256) passes preflight and client smoke |
| ShortCut'er | 1.39 (c) | 2.1.3 → 2.1.3.0 | - | 2015-02-01 | [yes](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/ShortCuter&amp;SkinEditor/) | [thread](https://forum.team-mediaportal.com/threads/shortcuter-plugin-v2.121721) | SVN ShortCuter&SkinEditor; OutputType WinExe->Library, CompatibleVersion 1.39.0.0; 43 icons recovered from SVN; clean MPE1 726,245 B with Titan dialog skin and icons (45 files; built in &-free temp path because MPEMaker hangs on & in path); process plugin starts in x64 test client; release gheitmann/ShortCuter v2.1.3.0 passes preflight and client smoke |
| SkinInfo | 1.39 (c) | 1.0.0 | - | 2023-11-23 | no | - | official release by PBK, AnyCPU, loads in x86 and x64 |
| W7 Caller ID | 1.39 (c) | 3.0.1.0 → 1.3.0.0 | - | 2013-03-12 | [yes](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/CallerId/) | - | SVN CallerId; builds x64 AnyCPU; Outlook lookup late-bound (no Office PIA); CallerIdPlugin and ISDN Caller-ID start in x64 and x86 (ISDN reports no CAPI card); release gheitmann/CallerId v1.3.0.0 (MPE1 86,378 B + SHA256) passes preflight and client smoke (x64 + x86) |
| WiFiManager | 1.39 (c) | 1.1.0 → 1.1.0.0 | - | 2013-09-22 | [yes](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/WiFiManager/) | - | SVN WiFiManager; new Titan skin XML (title, Scan, Refresh List, facade controls), missing hover/Secure/WiFi PNGs recovered; clean MPE1 61,741 B (5 files); window 4855 opens and renders in x64 Titan client; WLAN enumeration requires WLAN API access (non-elevated test got access denied, no networks listed); release gheitmann/WiFiManager v1.1.0.0 passes preflight and smoke |
| World Weather Lite (SharpDX) | 1.39 (c) | 1.3.4 | - | 2024-01-28 | no | [thread](https://forum.team-mediaportal.com/threads/world-weather-lite-sharpdx-1-1-0.141119) | x64, SharpDX: loads in the 1.39 x64 client (file version 1.3.4.0, 1213 ms); its source repo epbk/MediaPortal-1-Plugins is 404, but the binary is unobfuscated (60 readable types, ILSpy-recoverable); installs HtmlAgilityPack 1.11.46 into %Base% |
| YAC Listener Caller-ID | 1.39 (c) | 1.1.4.2 → 1.3.0.0 | - | 2014-01-30 | [yes](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/CallerId/) | [thread](https://forum.team-mediaportal.com/threads/yac-listener-caller-id.124247) | SVN CallerId; builds x64 AnyCPU; Outlook lookup late-bound (no Office PIA); CallerIdPlugin and ISDN Caller-ID start in x64 and x86 (ISDN reports no CAPI card); release gheitmann/CallerId v1.3.0.0 (MPE1 86,378 B + SHA256) passes preflight and client smoke (x64 + x86) |
| Yahtzee | 1.39 (c) | 0.3 → 0.3.0.2 | - | 2010-10-30 | [yes](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Yahtzee/) | - | SVN Yahtzee; fixed LocalizeStrings duplicate culture-key crash; recovered missing skin/dice/sound assets; duplicate skin ids and togglebutton->checkbutton fixed; clean MPE1 with Titan skin assets; window 22031923 opens with dice, scorecard and controls in x64 Titan client; release gheitmann/Yahtzee v0.3.0.2 (MPE1 2,976,616 B + SHA256) passes preflight and client smoke |

## 3. Builds against 1.39, runtime test still open

| Plugin | 1.39 | Version | Last change | Change before 1.39 | Code | Support | Note |
|---|---|---|---|---|---|---|---|
| Hebrew Subtitle Downloader | build open | 2.2.3.144 | 2013-09-02 | - | [yes](https://code.google.com/archive/p/hebrewsubtitledownloader/) | - | Google Code archive; builds x64; runtime test and MPE1 open |
| NotificationBar | build open | 0.8.3.0 | 2012-08-05 | - | [yes](https://code.google.com/archive/p/mpnotificationbar/) | - | Google Code archive; builds x64; runtime test and MPE1 open |

## 4. No port needed

| Plugin | 1.39 | Version | Last change | Change before 1.39 | Code | Support | Note |
|---|---|---|---|---|---|---|---|
| MPTagThat | no port | 1.0.0.466 | 2023-12-14 | - | [yes](https://github.com/MediaPortal/MPTagThat-2) | - | standalone tool, not an MP plugin |
| MPTvScheduler for Android | no port | 1.5.17 | 2018-09-27 | - | no | [thread](https://forum.team-mediaportal.com/threads/mpextended-mobil-access-for-mp2-only-for-tv-access.137797) | external Android client app (MPExtended); not an MP plugin |
| TvPortal for AppleTV | no port | 1.9 | 2018-06-01 | - | no | [thread](https://forum.team-mediaportal.com/threads/tvportal-appletv-tv-frontend.134847) | external tvOS client app (MPExtended); not an MP plugin |
| TvPortal for iOS | no port | 1.9 | 2018-06-01 | - | no | - | external iOS client app (MPExtended); not an MP plugin |
| HTPCInfo Gauge Image Creator | no port | 1.1.1 | 2016-02-20 | - | [yes](https://github.com/gheitmann/HTPCInfo) | [thread](https://forum.team-mediaportal.com/threads/htpcinfo-plugin-v1-11-3-for-mediaportal-1-3-0-and-higher.68791) | standalone EXE, no MediaPortal binding |
| World Weather Lite | no port | 1.7.1 | 2016-02-20 | - | no | [thread](https://forum.team-mediaportal.com/threads/worldweather-lite.115486) | ships with the 1.39 x64 setup (AnyCPU) |
| HTPCInfo TVServer Monitor | no port | 1.3.0 | 2016-01-16 | - | [yes](https://github.com/gheitmann/HTPCInfo) | - | its job is done by HTPCInfo 2.x |
| EasyMote | no port | 1.9.0.0 | 2015-09-12 | - | no | [thread](https://forum.team-mediaportal.com/threads/easymote-plug-in.107102) | external Android remote app; easymote.com gone; not an MP plugin |
| MPCoreChanger | no port | 1.5.0.0 | 2014-02-24 | - | [yes](https://github.com/ambilight-4-mediaportal/MPCoreChanger) | - | obsolete: Core.dll changes included since MP 1.6 |
| PowerScheduler++ | no port | 1.4.0.1 | 2013-07-07 | - | [yes](https://github.com/MediaPortal/MediaPortal-1) | - | part of the MediaPortal core since 1.5 |
| aMPdroid | no port | 1.1.0 | 2012-11-29 | - | [yes](https://code.google.com/archive/p/a-mp-droid/) | - | external Android client (WifiRemote/GMA); not an MP plugin |
| xpTunes | no port | 0.0.0.7 | 2012-09-08 | - | no | - | Windows Sidebar gadget; not an MP plugin |
| HECo - Home Entertainment Control | no port | 1.0.0 | - | - | no | [thread](https://forum.team-mediaportal.com/threads/heco-home-entertainment-control-app.126818) | external client app (hecp-app.com); not an MP plugin |
| iPiMP | no port | 5.1.0 | - | - | [yes](https://code.google.com/archive/p/ipimp/) | - | external ASP.NET web interface (IIS); not an MP1 plugin |

## 5. Portable with small effort (S, up to 2 person-days)

| Plugin | 1.39 | Version | Last change | Change before 1.39 | Code | Support | Note |
|---|---|---|---|---|---|---|---|
| DVDArt Plugin | portable S | 1.0.4.6 | 2023-04-12 | - | [yes](https://github.com/Mediaportal-Plugin-Team/DVDArt) | [thread](https://forum.team-mediaportal.com/threads/dvdart-plugin-that-scrapes-fanart-tv-for-dvd-cover-art-of-you-movie-collection-in-movingpictures.112847) | Upstream AnyCPU v1.0.5.108 (2024); build/package/test open |
| Message Plugin | portable S | 1.0.1.1 | 2013-06-29 | - | [yes](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MessagePlugin/) | [thread](https://forum.team-mediaportal.com/threads/message-plugin.120102) | SVN source; old messaging plugin; retarget + MPE1 open |
| MyVolume | portable S | 1.0.6 | 2011-09-08 | - | [yes](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/MyVolume/) | - | No source: github.com/jgm509/MyVolume returns 404 (deleted/private); SVN has only 1.0.5/1.0.6 MPE1. Original 1.0.6 binary tested on 1.39 x64: preflight/smoke PASS, MyVolume.dll loads and process starts, but loadConfig reports StringToNumber format error on the old/empty config (needs setup Save and Close); not released |
| MySports | portable S | 1.0.0.0 | - | - | [yes](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Sport/) | [thread](https://forum.team-mediaportal.com/threads/mysports-plugin.131737) | No source: github.com/edalex86/MySports contains only README (no commits with code). Original 1.0.0.0 binary tested on 1.39 x64: preflight/smoke PASS, plugin loads/starts and creates DB tables, but all_sports.php returns HTTP 400 (TheSportsDB v1 URL rejected) and the old DefaultWideHD skin leaves no content under Titan; not released |

## 6. Portable with medium effort (M, 3 to 10 person-days)

| Plugin | 1.39 | Version | Last change | Change before 1.39 | Code | Support | Note |
|---|---|---|---|---|---|---|---|
| MediaPortal IPTV filter and url source splitter | portable M | 2.2.32.9788 | 2026-11-28 | - | [yes](https://github.com/MediaPortal/MediaPortal-1/tree/MP1-4155-FEAT-Merge_of_IPTV_filter_and_MediaPortal_Url_Source_Splitter) | [thread](https://forum.team-mediaportal.com/threads/merging-mediaportal-url-source-splitter-iptv-filter.121165) | Forum 2026-12-15: source in MediaPortal/MediaPortal-1 branch MP1-4155-FEAT-Merge_of_IPTV_filter_and_MediaPortal_Url_Source_Splitter; DirectShow filter x64 build/test open |
| File Explorer | portable M | 1.6.2.0 | 2023-08-17 | - | [yes](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/File%20Explorer/) | [thread](https://forum.team-mediaportal.com/threads/file-explorer.72076) | SVN source (1.7.0.0); in-MP file manager (browse, copy, move, rename, delete); retarget + MPE1 open |
| mvCentral | portable M | 1.0.3.432 | 2023-05-25 | - | [yes](https://github.com/andrewjswan/mvcentral) | - | Forum 2026-12-15 reports working in 1.39; upstream fork andrewjswan/mvcentral; build/test open |
| My Emulators 2 | portable M | 0.3.3.0 | 2021-04-09 | - | [yes](https://github.com/brownard/MyEmulators2) | - | SVN + GitHub source; larger rework; retarget + MPE1 open |
| CECRemote | portable M | 0.9.7 | 2016-02-28 | - | [yes](https://github.com/andrewjswan/CECRemote) | [thread](https://forum.team-mediaportal.com/threads/cecremote-control-mediaportal-using-your-tvs-remote.114029) | Forum 2026-12-15 reports working in 1.39; upstream fork andrewjswan/CECRemote; libcec x64 to verify |
| CentralizedDatabase | portable M | 0.6.0.4 | 2015-02-14 | - | [yes](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/CentralizedDatabase/) | [thread](https://forum.team-mediaportal.com/threads/centralizeddatabase.129630) | SVN source; multi-HTPC database/folder sync; retarget + MPE1 open |
| AirPlayer | portable M | 0.5.0.0 | 2014-10-11 | - | [yes](https://github.com/brownard/ShairportSharp) | [thread](https://forum.team-mediaportal.com/threads/airplayer-airport-express-speaker-emulator.124789) | GitHub source; AirPlay server + MP plugin; retarget + MPE1 open |
| MediaPortal Url Source Splitter | portable M | 1.0.0.3312 | 2014-08-07 | - | [yes](https://github.com/MediaPortal/MediaPortal-1/tree/MP1-4155-FEAT-Merge_of_IPTV_filter_and_MediaPortal_Url_Source_Splitter) | - | Forum 2026-12-15: source in MediaPortal/MediaPortal-1 branch MP1-4155-FEAT-Merge_of_IPTV_filter_and_MediaPortal_Url_Source_Splitter; DirectShow filter x64 build/test open |
| MyScoreCenter | portable M | 2.12.0.0 | 2014-05-04 | - | [yes](https://code.google.com/archive/p/scorecenter/) | - | Google Code source archive; configurable web scraping |
| Canadian Weather Using Environment Canada Content | portable M | 0.9.9.5 | 2012-01-18 | - | [yes](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/CanadianWeather/) | - | SVN source; Environment Canada feed URLs to check; retarget + MPE1 open |
| PureAudio Music Player | portable M | 0.2.4.0 | 2011-10-29 | - | [yes](https://code.google.com/archive/p/pureaudio-mediaportal-plugin/) | - | Google Code source archive; external WASAPI player |
| Download central | portable M | 1.05.101 | 2011-01-03 | - | [yes](https://code.google.com/archive/p/dlcentral/) | - | Google Code source archive; download-manager integration |
| Shoutcast Directory | portable M | 0.9.5.0 | - | - | [yes](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/ShoutcastDirectory/) | - | SVN source; SHOUTcast directory API to update; retarget + MPE1 open |
| Translator | portable M | 1.0 | - | - | [yes](https://code.google.com/archive/p/mp-translator/) | - | Google Code source archive; web translation endpoints to review |

## 7. Not rescuable — separate list

### 7.1 No source code exists

| Plugin | 1.39 | Version | Last change | Change before 1.39 | Code | Support | Note |
|---|---|---|---|---|---|---|---|
| WTV Organizer | blocked (L) | 1.0.14.0 | 2022-12-28 | - | no | - | No public source found; depends on retired TheTVDB v1; needs new v4 client and WTV metadata rewrite (L). |
| MPDisplay++ - Avallanche Skin | blocked (L) | 1.0.0.0 | 2017-11-04 | - | no | - | MPDisplay++ Avallanche skin (4:3) for discontinued second-screen host; mpdisplay2.de dead; skin only, blocked (L). |
| MPDisplay++ - Extended Display/Touchscreen Plugin | blocked (L) | 1.2.0.0 | 2017-07-18 | - | no | [thread](https://forum.team-mediaportal.com/threads/mpdisplay-v0-9-5-0.123027) | Second GUI/touchscreen host for external displays; mpdisplay2.de dead; no source repository found; complete host rewrite needed (L). |
| World Weather (original) | blocked (L) | 1.9.1 | 2016-02-20 | - | no | - | Binary only, no repository found; superseded by World Weather 1.3.x (running) and World Weather Lite (core). |
| MPDisplay++ - Avalon Skin | blocked (L) | 1.1.0.0 | 2016-01-12 | - | no | - | MPDisplay++ Avalon skin (4:3) for discontinued second-screen host; mpdisplay2.de dead; skin only, blocked (L). |
| MPDisplay++ - Avallanche Skin (WideScreen) | blocked (L) | 1.0.0.0 | 2015-10-25 | - | no | - | MPDisplay++ Avallanche skin (16:9) for discontinued second-screen host; mpdisplay2.de dead; skin only, blocked (L). |
| MPDisplay++ - Streamed Skin (Widescreen) | blocked (L) | 1.0.0.0 | 2015-10-25 | - | no | - | MPDisplay++ Streamed skin (16:9) for discontinued second-screen host; mpdisplay2.de dead; skin only, blocked (L). |
| MPDisplay++ - StreamedMP Skin | blocked (L) | 1.0.0.0 | 2015-10-25 | - | no | - | MPDisplay++ StreamedMP skin for discontinued second-screen host; mpdisplay2.de dead; skin only, blocked (L). |
| TVAnytime | blocked (L) | 1.6.0.5 | 2014-12-25 | - | no | [thread](https://forum.team-mediaportal.com/threads/plugin-tvanytime.117439) | No public source found; old x86 SQLite database plus IMDb scrape; 1.39 rebuild needs a 64-bit store and scraper (L). |
| Essential Widescreen | blocked (L) | 0.9.5.2 | 2014-11-24 | - | no | - | MPDisplay++ skin (Essential Widescreen); host discontinued, mpdisplay2.de dead, no source; cannot run on 1.39 (L). |
| Essential | blocked (L) | 0.9.5.2 | 2014-11-24 | - | no | - | Skin for discontinued MPDisplay++ second-screen host; vendor site mpdisplay2.de dead; host source missing; not portable (L). |
| EventGhostPlus | blocked (L) | 1.1.3.5 | 2014-11-03 | - | no | [thread](https://forum.team-mediaportal.com/threads/eventghostplus.113463) | No public source found; sends and receives EventGhost events; binary only; rebuild around EventGhost event protocol (L). |
| ARC - Audio Renderer Changer | blocked (L) | 0.9.3 | 2014-07-10 | - | no | - | No source found; switches Windows audio endpoints via CoreAudio; binary only; new device-switch implementation needed (L). |
| Media Slayer | blocked (L) | 1.7.3 | 2014-01-01 | - | no | - | No public source found; orchestrates external encoder tools; a new scheduling/conversion plugin would be needed (L). |
| MP Photo Slideshow | blocked (L) | 1.0.0.4 | 2013-10-16 | - | no | [thread](https://forum.team-mediaportal.com/threads/plugin-alpha-mp-photo-slideshow.121708) | No source found; picture slideshow with templates; binary only; rebuild from scratch needed (L). |
| MyWebradio | blocked (L) | 1.4.4.0 | 2013-09-23 | - | no | [thread](https://forum.team-mediaportal.com/threads/webradio-plugin-ohne-tv-test-hilfe-gesucht.118441) | No source found; ships an 8000+ station list; binary only; rebuild needs fresh station list and player code (L). |
| MP3D | blocked (L) | 1.4 | 2013-08-09 | - | no | [thread](https://forum.team-mediaportal.com/threads/beta-update-2011-10-15-mp3d-render-3d-videos-via-mediaportal.85727) | Codeplex project offline, no GitHub mirror found; 3D video output plugin; source missing, would need new render path (L). |
| iSpy | blocked (L) | 1.1.7.0 | 2013-07-29 | - | no | - | No source found; legacy iSpy surveillance connection; software now Agent DVR; new camera client needed (L). |
| meteo.hr | blocked (L) | 1.1.1 | 2013-07-21 | - | no | - | No source found; scrapes meteo.hr forecasts for Croatia; binary only; rewrite needs a maintained parser (M-L). |
| Smart Playlists | blocked (L) | 1.1.4.7 | 2013-07-07 | - | no | - | No source found; builds smart playlists from the music database; binary only; full 1.39 rebuild needed (L). |
| Asterisk Caller ID Lookup | blocked (L) | 0.4 | 2013-06-22 | - | no | [thread](https://forum.team-mediaportal.com/threads/new-plugin-asterisk-caller-id-notify-acid-notify.109939) | No source found; queries Asterisk AMI for caller number/photo; binary only; new AMI parser needed (L). |
| WOL-PowerManager | blocked (L) | 0.5.0.4 | 2012-10-01 | - | no | - | No source found; sends Wake-on-LAN packets at MP start/exit; binary only; small rewrite not started (L). |
| MP Upnp Renderer | blocked (L) | 2.2.0.5 | 2012-07-07 | - | no | - | No source found; exposes a UPnP/DLNA renderer from the MP process; binary only; new UPnP stack needed for 1.39 (L). |
| MP ONLINE MIXES | blocked (L) | 1.0.0.2 | 2012-06-29 | - | no | [thread](https://forum.team-mediaportal.com/threads/new-plugin-mp-online-mixes.108988) | No source found; searches SoundCloud for DJ mixes; binary only; rewrite needs SoundCloud API/scraper (L). |
| RAW Picture Viewer | blocked (L) | 0.3.0.3 | 2012-06-15 | - | no | [thread](https://forum.team-mediaportal.com/threads/raw-viewer-plugin-for-mediaportal-1-2-0.106245) | No source found; shows RAW camera images; depends on installed RAW codecs; binary only; new codec integration needed (L). |
| MPStreamRipper | blocked (L) | 0.0.1.2 | 2011-11-20 | - | no | - | No source found; front end for discontinued external streamripper binary; new stream capture backend needed (L). |
| Bluray Handler 0.9.7 | blocked (L) | 0.9.7.30 | 2011-10-25 | - | no | - | No source found; wraps the MP player factory to detect Blu-ray playback and launch external player; binary only (L). |
| HNBTecaj | blocked (L) | 1.1.1 | 2011-09-29 | - | no | - | No source found; Croatian National Bank exchange rates; binary only; small rewrite not started (L). |
| eventTrigger | blocked (L) | 1.4 | 2011-09-08 | - | no | - | No source found; project site htpcsolutions.com gone; EventGhost/Girder event trigger; rewrite from scratch (L). |
| EndlessCheez | blocked (L) | 1.0.1 | 2011-07-16 | - | no | - | No source found; MP 1.2 BETA mini game; binary only; low value for a 1.39 rewrite (L). |
| Web Radio Importer | blocked (L) | 0.2.0.0 | 2011-05-10 | - | no | - | No source found; imports web-radio stream lists into TV Server channels; binary only; TV Server stream API rewrite needed (L). |
| MuSh-Stopper | blocked (L) | 1.0.0.1 | 2011-01-07 | - | no | - | No source found; catalog marks no longer available; stopped apps launched by MultiShortcut; small rewrite not started (L). |
| GuiControlsDemo | blocked (L) | 02 | 2010-11-14 | - | no | - | No source found; demo of controls available to skin/plugin developers; only a sample, rebuild not planned (L). |
| Streamradio | blocked (L) | 0.6.5.1 | 2010-10-30 | - | no | - | No source found; BASS-based streaming radio plugin; binary only; new audio pipeline and station handling needed (L). |
| DirecTV SHEF IP Control | blocked (L) | 1.2 | - | - | no | - | No source found; controls DirecTV receivers by SHEF IP commands; binary only; local HTTP command rewrite possible (L). |
| EmailScheduler | blocked (L) | 1.0.6.0 | - | - | no | - | No source found; author stopped development; binary only; complete rebuild needed if still wanted (L). |
| MPDisplay++ - Avalon Skin (Widescreen) | blocked (L) | 1.1.0.0 | - | - | no | - | MPDisplay++ Avalon skin (16:9) for discontinued second-screen host; mpdisplay2.de dead; skin only, blocked (L). |
| MPDomoticz | blocked (L) | 0.0.0.2 | - | - | no | [thread](https://forum.team-mediaportal.com/threads/mpdomoticz-a-plugin-for-domoticz.126633) | No source found; reads Domoticz home-automation sensors; binary only; Domoticz HTTP API rewrite needed (L). |
| MPSeries mover | blocked (L) | 1.0.0.2 | - | - | no | [thread](https://forum.team-mediaportal.com/threads/mpseries-mover.137484) | No source found; small utility moving downloaded episode files into series folders; binary only (L). |
| MyChitChat | blocked (L) | 1.0.0 | - | - | no | - | No source found; MP 1.2 BETA chat plugin; binary only; complete rewrite needed (L). |
| Recordings Copier and Deleter | blocked (L) | 1.0.0.0 | - | - | no | - | No source found; watches TV Server recordings and copies/deletes them on a NAS; new TV Server API client needed (L). |
| Satellite Manager | blocked (L) | 0.0.1 | - | - | no | - | No source found; updates satellite tuning data from websites; binary only; scraper and TV Server DB rewrite needed (L). |
| TEMPer | blocked (L) | 1.0.2 | - | - | no | - | No source found; reads USB TEMPer temperature sensors; binary only; HID sensor code must be rewritten (L). |

### 7.2 The external service is gone

| Plugin | 1.39 | Version | Last change | Change before 1.39 | Code | Support | Note |
|---|---|---|---|---|---|---|---|
| BrowseTheWeb | blocked (L) | 1.7.0.0 | 2020-11-13 | - | [yes](https://github.com/Mediaportal-Plugin-Team/BrowseTheWeb) | [thread](https://forum.team-mediaportal.com/threads/browse-the-web-webbrowser.107285) | Source exists, but GeckoFX 45 embedded browser is x86-only; 1.39 port needs WebView2/Chromium rewrite (M-L). |
| My Anime 3 | blocked (L) | 3.7.3 | 2020-08-15 | - | [yes](https://github.com/ShokoAnime/MyAnime3) | [thread](https://forum.team-mediaportal.com/threads/my-anime-3.107475) | Source in archived repo; depends on Shoko and retired TheTVDB v1; needs Shoko API and TVDB v4 rewrite (L). |
| Stocks & Indices (deprecated) | blocked (L) | 1.9.1 | 2019-05-17 | - | no | - | No source found; deprecated by author; finance feeds retired; rewrite needs a current finance API (M-L). |
| Flash Games | blocked (L) | 1.0.0.8 | 2015-02-07 | - | [yes](https://code.google.com/archive/p/mp-flashgames/) | [thread](https://forum.team-mediaportal.com/threads/new-plugin-flash-games-1-0-0-3.125115) | Google Code source exists; Adobe Flash Player and Unity Web Player are discontinued; no runtime for the games (L). |
| NetflixAlpha | blocked (L) | 0.1.2.3 | 2014-05-28 | - | no | [thread](https://forum.team-mediaportal.com/threads/netflix-plugin-netflixalpha.119145) | No source found; used retired Netflix API; project site gone; no viable plugin path on 1.39 (L). |
| Google Calendars | blocked (L) | 1.0.12.0 | 2014-01-03 | - | no | - | No source found; Google Calendar GData API retired; replacement needs OAuth and Calendar API v3 (M-L). |
| MyVideoRedo | blocked (L) | 0.9.0.2 | 2013-08-17 | - | [yes](https://github.com/bpohvoodoo/MPVideoRedo5) | - | Source exists, but VideoReDo editor was discontinued; needs another editor integration or removal (L). |
| My Anime 2 | blocked (L) | 2.6.2.4 | 2012-08-07 | - | no | - | No source found; superseded by My Anime 3, itself blocked on Shoko/TheTVDB v1; old code not worth porting (L). |
| yrWeather | blocked (L) | 1.3.0.0 | 2012-07-23 | - | no | [thread](https://forum.team-mediaportal.com/threads/yrweather-plugin-1-0-2-0.85925) | No source found; legacy yr.no place forecast feed retired; new locationforecast API client needed (S-M). |
| Pandora MusicBox | blocked (L) | 1.3.3 | 2012-07-20 | - | [yes](https://code.google.com/archive/p/pandora-musicbox/) | - | Google Code source archived; unofficial Pandora API is region/account-bound and broken; no official API (L). |
| HeadWeb | blocked (L) | 0.0.1.155 | 2012-06-17 | - | [yes](https://github.com/pilehave/headweb-mp) | - | Source exists (GitHub and Google Code), but Nordic rental store HeadWeb is closed; service and API gone (L). |
| MyPlexMedia | blocked (L) | 1.5.0 | 2012-05-19 | - | no | - | No source found; browsed legacy Plex Media Server library XML; old flow retired; new Plex client needed (L). |
| Youtube.Fm | blocked (L) | 0.8.3.305 | 2012-02-10 | - | [yes](https://github.com/andrewjswan/youtube-fm-for-mediaportal) | - | Source mirror andrewjswan/youtube-fm-for-mediaportal (447 files, 2015); YouTube Data API v2 retired; current API needs a new plugin/API v3 rewrite (L). |
| BBC Weather | blocked (L) | 0.4.1.47 | 2011-11-24 | - | no | - | No source found; public BBC weather feeds retired; rewrite needs alternative forecast provider and parser (M-L). |
| Opera Mobile Launcher (Web Browser) | blocked (L) | 0.3 | 2011-10-28 | - | no | - | No source found; launched discontinued Opera Mobile Emulator; replace with plain external-browser launcher (S-M). |
| My Netflix | blocked (L) | 1.4.1 | 2011-10-07 | - | no | - | No source found; Netflix instant-view/queue API and DRM playback retired; no viable plugin path (L). |
| Online photos&friends | blocked (L) | 0.4.3.0 | 2010-10-30 | - | [yes](https://code.google.com/archive/p/social-plugin/) | - | SVN source exists; Hi5, PicasaWeb, Facebook and Flickr endpoints retired; needs modern OAuth photo APIs (L). |
| Videoload Plugin (German only) | blocked (L) | 0.2 | 2010-10-28 | - | no | - | No source found; Videoload.de streaming store closed; DRM service gone (L). |
| Mein Kinoprgramm | blocked (L) | 1.5.1 | - | - | no | - | Catalog marks it non-functional; cinema data source gone; no source found; needs new listings provider (L). |
| museMote Server for iPad | blocked (L) | 1.0.0.0 | - | - | no | - | No source found; companion iPad app and vendor site gone; server protocol unavailable (L). |
| Netflix Wrapper | blocked (L) | 1.0.0.1 | - | - | [yes](https://github.com/sytone/MediaPortalNetflixWrapper) | [thread](https://forum.team-mediaportal.com/threads/new-plugin-netflix-wrapper.125254) | GitHub source exists; wrapped Netflix website UI; DRM and player changes make the wrapper unusable (L). |
| OnDemand | blocked (L) | 0.0.0.1 | - | - | [yes](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/OnDemand/) | - | SVN source exists; needs discontinued Silverlight and UK catch-up DRM streams; not portable without new web/DRM path (L). |
| TV Server Thumbnailer Script | blocked (L) | 2012.10.28 | - | - | no | [thread](https://forum.team-mediaportal.com/threads/tv-thumbnailer-custom-rec-tv-thumbs-better-h264-support.113415) | No source found; helper script for TV Server thumbnails using retired TheTVDB v1 and fanart.tv; new script needed (S-M). |

### 7.3 Blocked by 32-bit native code

| Plugin | 1.39 | Version | Last change | Change before 1.39 | Code | Support | Note |
|---|---|---|---|---|---|---|---|
| Burner | blocked (L) | 1.1.0.22 | 2011-09-17 | - | [yes](https://svn.code.sf.net/p/mp-plugins/code/trunk/plugins/Burner/) | - | Source exists; burns via madlldlib, MediaInfo and Cygwin DLLs loaded in-process (x86); no x64 burning stack (L). |

## 8. Recommendations for skin updates

**Playbook for the next skins:** [SKIN-PORT-PLAN.md](SKIN-PORT-PLAN.md) - phase model, tooling, the community tag list and the measured per-skin effort.

Before a skin is ported again, its forum category has to be checked - the repository entry is often older than what the community uses. Findings from this pass:

| Skin | What the forum has and recommendation |
|---|---|
| aMPed | [aMPed HD (1920x1080)](https://forum.team-mediaportal.com/threads/amped-hd-1920-x-1080-based-on-amped-v3-6-3-2060.132480/) - a 1080p variant on the same 3.6.3.2060 base, thread active until February 2018; [Fixes for Amped](https://forum.team-mediaportal.com/threads/fixes-for-amped.138246/) updated April 2025 — **done in 4.1.0**: the HD layout is merged value by value (11,193 geometry values, 0 deviations), artwork stays ours; Fixes-for-Amped thread reviewed 15 Dec 2026: no patches/attachments posted, the 2018 Radio Guide/include findings are fixed in 4.1.0.0, the April 2025 MyFilms fanart question is unresolved upstream |
| StreamedMP | active thread *StreamedMP MP x64 support* (October 2025): the standalone EXE installer refuses MP x64, manual copy works but the mediastream font must be copied to %Fonts%; source is github.com/damienhaynes/streamedmp (master 2026-05-17, release 3.2.2.0 2020), the repository entry is 3.2.1.0 from 2017 — **done in 3.2.3**: upstream master (2026-05-17) ported; four undefined fonts and missing core textures repaired, one oversized fanart scaled; old plugin DLLs dropped (skin runs without any plugin, verified with all third-party plugins disabled); worksheet: STREAMEDMP-WORKSHEET.md |
| MayaHD | thread activity November 2024 on 1.6.0.0 — check whether the 2024 posts contain patches newer than 1.7.0.0 before re-porting |
| LCARS | author asked that his skins are not forked (December 2026); his 11.5 from November 2023 is already 1920x1080 and loads on 1.39 — use catavolt's own release; the withdrawn port is not linked or distributed here |
| PureVisionHD | 12.6 released 28 November 2026, the most recently updated skin in the repository — if we support it, start from 12.6, never from the 2012 branch entries |
| Xtreme | 1.9.0.0 from July 2025 in repository and thread — current, a candidate for the next port |

General rule: the *newest in forum* column is the earlier warning system. A skin with an old repository entry can still be alive - LCARS (2023), Ares (2023), Titan Extended (2024) and Xtreme (2025) were all wrongly filed as dead in the first version of this list.

## 9. Summary

| Category | Count |
|---|---|
| Skins ported by this project | 11 |
| Skins shipped with MediaPortal 1.39 | 1 |
| Other skins in the repository | 30 |
| Plugins running on 1.39 | 88 |
| Plugins building, test open | 2 |
| Plugins needing no port | 14 |
| Portable, S | 4 |
| Portable, M | 14 |
| Blocked (no source, dead service, native code) | 67 |

## 10. How this page is produced

Generated from `entries.csv` (one row per repository entry: version, last update, author, thread, download link), `skindata.csv` (forum category and its newest thread per skin) and the assessment table in `gen_page2.py`. Regenerating keeps the wiki and the GitHub copy in sync.
