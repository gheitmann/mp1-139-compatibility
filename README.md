# MediaPortal 1.39 — plugin & skin compatibility overview

Status: **14 December 2026**. Maintained by the MediaPortal 1.39 port work
(GitHub: [gheitmann](https://github.com/gheitmann)). Corrections and additions
welcome — this list is meant to be community-maintained.

**Wiki version of this page (community-editable):**
https://www.team-mediaportal.com/wiki/display/MediaPortal1/MediaPortal+1.39+%E2%80%93+Plugin+and+Skin+Compatibility

## How to read this list

| Symbol | Meaning |
|---|---|
| **1.39 ✔** | built against the MediaPortal 1.39 assemblies, loaded in the 1.39 x86 **and** x64 client, package published |
| **1.39 (b)** | builds against 1.39 without changes, runtime test still open |
| **core** | functionality is part of MediaPortal 1.39 itself — nothing to port |
| **S** | portable, small effort: ≤ 2 person-days (references, retarget, package) |
| **M** | portable, medium effort: 3–10 person-days (real code changes) |
| **L** | not economic: > 10 person-days or a rewrite is needed |
| **dead** | no source code, or the external service the plugin depends on no longer exists |

MP 1.39 is the first MediaPortal release with an official **x64** client. A plugin
therefore has to exist as AnyCPU (or both x86 and x64) to run in both clients.
Most legacy plugins fail on one of three things: a 32-bit native library loaded
into the MediaPortal process, a reference to an assembly that no longer exists
(`WindowPlugins.dll`, `Microsoft.DirectX*`), or a web service that went away.

---

## 1. Skins (42 entries in the extension repository)

| Skin | Status | Notes |
|---|---|---|
| **TITANIUS** | **1.39 ✔** 1.8.0.x | port by this project, repo `gheitmann/Titanius`, x86 + x64 verified, 0 type errors in the tested windows |
| **aMPed** | **1.39 ✔** 4.0.5 | port by this project, repo `gheitmann/aMPed`, six menu plugins rebuilt for x86/x64, install/uninstall verified |
| **MayaHD** | **1.39 ✔** 1.8.0.0 | port by this project, repo `gheitmann/MayaHD`; Basic Home stays empty without its plugin dependencies |
| **Apollo** | **1.39 ✔** 1.2.0 | port by this project, repo `gheitmann/Apollo`, single-file installer + MPEI |
| **Backdrop** | **1.39 ✔** 1.39.0.33 | port by this project, repo `gheitmann/Backdrop`, AnyCPU menu editor |
| **DefaultWide HD** | **core** | ships with 1.39, the reference skin for both architectures |
| **Titan** | **core** | ships with 1.39, reference for legacy window layouts |
| **PureVisionHD 1080** | active upstream | catavolt maintains it in the forum; 1.39 status tracked there, not by this project |
| Titan Extended | dead | add-on pack for Titan, superseded by the 1.39 Titan |
| StreamedMP, StreamedMP MOD, StreamedMP HD Theme | dead | last release 2013, no source, no maintainer |
| Mustayaluca | dead | 2013, no source |
| LCARS | dead | 2013, no source |
| Athena | dead | no source |
| Avallanche | dead | no source |
| Avalon Skin, Maya Skin, Reflex Skin, Frames, Fidelity Skin | dead | no source |
| Black Glass, Black Glass Nova, Black Glass Nova HD, Black Glass HD | dead | no source |
| Xtreme, Xtreme eXtension Pack, X-Factor, Xface Skin, CLR, Four2Three | dead | no source |
| PureVision, PureVisionHD Blue, PureVisionHD Horizon, PureVisionHD Metro, PureVisionHD Xmas Edition | dead | older branches of the PureVision family |
| Black & White 1080, BleazleWide 8.1.1.0, Weather Backdrops for BleazleWide V8.1 | dead | no source |
| Xmas AddOn for Default wide skin, Xmas AddOn for Defaut (4x3) skin, Original Weather Logo(s)Pack | dead | decorative add-ons, no source |
| Ares (skin) | dead | only the Ares *plugin* is still maintained |

**Reading the skin list:** only five skins have been brought to 1.39 by this
project, two ship with MediaPortal, one is maintained upstream. The remaining 34
entries are 10–13 years old, have no source code and no maintainer; reviving them
means a rewrite, not a port. Skins are also the cheapest category to revive -
they are XML and images, no native code - so any of them can be ported if someone
takes ownership.

---

## 2. Plugins already running on 1.39 (verified, published)

| Plugin | Status | Package / source |
|---|---|---|
| My Lyrics | **1.39 ✔** 2.2.2.311 | `gheitmann/MyLyrics` |
| IMDb+ | **1.39 ✔** 2.1.0.581 | `gheitmann/IMDbPlus` (needs Moving Pictures for the scraper) |
| Trailers | **1.39 ✔** 1.3.5.126 | `gheitmann/Trailers` (needs OnlineVideos) |
| Fanart Handler | **1.39 ✔** 4.0.5.999 | `gheitmann/FanartHandler` |
| Latest Media Handler | **1.39 ✔** 2.5.0.2026 | `gheitmann/LatestMediaHandler` |
| WifiRemote | **1.39 ✔** 0.8.5.2026 | `gheitmann/WifiRemote` |
| MyShares | **1.39 ✔** 0.1.1.0 | `gheitmann/MyShares` |
| MyMenu | **1.39 ✔** 1.5.0.0 | `gheitmann/MyMenu` |
| MySleepTimer | **1.39 ✔** 2.0.3.0 | `gheitmann/MySleepTimer` |
| Audio Switcher | **1.39 ✔** 1.1.3.5 | `gheitmann/AudioSwitcher` |
| Video Background Auto Switcher | **1.39 ✔** 1.0.5.1 | `gheitmann/VideoBackgroundAutoSwitcher` |
| OnlineVideos | **1.39 ✔** 2.9.2 | upstream repo, builds against `MediaPortalInstallPath`; required by Trailers |
| World Clock | **1.39 ✔** 2.0.0 | `gheitmann/WorldClock` (clean-room rebuild) |
| World News | **1.39 ✔** 2.1.0 | `gheitmann/WorldNews` |
| World Places | **1.39 ✔** 2.1.5 | `gheitmann/WorldPlaces`; its webcam source is dead, replacement source still open |
| Volume Control | **1.39 ✔** 1.0.1 | `gheitmann/VolumeControl` |
| VoiceMemo | **1.39 ✔** 1.0.1 | `gheitmann/VoiceMemo` |
| HTPCInfo | **1.39 ✔** 2.0.7 | `gheitmann/HTPCInfo` |
| Bing Image | **1.39 ✔** | `gheitmann/BingImage` |
| MailTip / MediaTip | **1.39 ✔** | `gheitmann/MailTip`, `gheitmann/MediaTip` |
| Power Control / Screen Control / Sleep Control | **1.39 ✔** | `gheitmann/PowerControl`, `ScreenControl`, `SleepControl` |
| ShowTimes | **1.39 ✔** | `gheitmann/ShowTimes` |
| APOD (Astronomy Picture of the Day) | **1.39 ✔** | `gheitmann/APODPlugin` |
| GUIWikipedia | **1.39 ✔** | `gheitmann/GUIWikipedia` |
| Extensions (MPEI) | **1.39 ✔** 1.6.0.7 | `gheitmann/MPEIPlugin` |
| LogoManager | **1.39 ✔** | `gheitmann/MediaPortal-LogoManager` |

**26 plugins** run on 1.39 today, 22 of them with a published release.

---

## 3. Builds against 1.39, runtime test still open

| Plugin | Result | What is left |
|---|---|---|
| Ares (plugin) | builds, 0 errors | runtime check in both clients |
| TVServerKodi | builds, 0 errors | needs a TV server for a real test |
| Schedules Direct | builds, 0 errors | needs a TV server |
| TV-Movie EPG Import++ (VB) | builds, 0 errors | runtime check |
| Global Music Search | builds, 0 errors | runtime check |
| MultiShortcut | builds, 0 errors | needs one config section per instance |
| InfoService | builds after excluding one debug file | runtime check |
| SubCentral + SubtitleDownloader | builds after NuGet restore | runtime check |
| MP-MediaInfo | library, needs net472 retarget | used by several plugins |

These are packaging and verification work, not code work.

---

## 4. No port needed

| Plugin | Why |
|---|---|
| PowerScheduler++ | part of the MediaPortal core since 1.5; 1.39 ships `PowerSchedulerClientPlugin.dll` |
| World Weather Lite | 1.39 x64 setup already ships `plugins\Windows\WorldWeatherLite.dll` (AnyCPU); only the x86 setup lacks it |
| HTPCInfo Gauge Image Creator | standalone WinForms EXE, no MediaPortal binding |
| MPTagThat 2 | standalone tag editor for .NET 10, not an MP plugin |
| HTPCInfo TVServer Monitor | standalone tray tool; its job is already done by HTPCInfo 2.x |

---

## 5. Portable with small effort (S, ≤ 2 person-days)

| Plugin | Effort | What has to be done |
|---|---|---|
| MovPicNFO | S–M | managed SQLite, check the Moving Pictures 1.39 database schema |
| EPG Cleaner & Schedule Repair | S–M | public hook `ITvServerEvent` / `ImportEpgPrograms`, retarget only |
| ComSkip Monitored | S | no source — rebuild: queue plus `Process.Start("comskip.exe")`; Comskip itself is alive |
| SkinInfo | S | no source — rebuild, shows date/time tags |
| NetworkDriveReconnector | S | no source — rebuild with `WNetAddConnection2`, a few hours |
| Update Control | S | `WUApiLib`, needs admin rights, low value |
| MyPrograms | S–M | base class `WindowPlugins.WindowPluginBase` → `Common.GUIPlugins.WindowPluginBase`, DirectX textures → `GUITextureManager` |
| Intelligent Frame Correction | S–M | black-bar scanner against the 1.39 player |
| World Weather (reduced) | S–M | keep a couple of providers, replace the dead ones |
| mpNZB | S–M | SABnzbd API works, bundled Newznab feeds are dead |

---

## 6. Portable with medium effort (M, 3–10 person-days)

| Plugin | Effort | What has to be done |
|---|---|---|
| TVWishList | M | best candidate: no external service, only EPG and database |
| TsBufferExtractor | M | cast on `TvService.TVController` and remoting port 9998 against the x64 TV service |
| MPCleaner | M | SQLite interop x86 → MediaPortal's own SQLite or an x64 build |
| World Weather (full) | M–L | 10 providers, 5 of them dead; needs a new provider layer |
| RadioTime | M | source is from 2009; `radiotime.com` is dead, the TuneIn OPDL endpoint still works |
| My Films | L | thumbnailer chain (MTN, ffmpeg 55) is 32-bit **inside** the MediaPortal process |

---

## 7. Not rescuable — separate list

### 7.1 No source code exists (rewrite only)

| Plugin | Situation |
|---|---|
| World Weather (original) | only a binary package; 7 assemblies all x86 + `32BITREQUIRED`; no repository anywhere |
| TVAnytime | no source; x86 `System.Data.SQLite` plus IMDb scraping |
| WTV Organizer | no source; `C3.DirectShow`/`C3.Win32` x86 |
| Media Slayer | no source; would need encoder orchestration and metadata rebuilt from scratch |
| ComSkip Monitored | no source, but trivial — see section 5 |
| SkinInfo | no source, but trivial — see section 5 |
| NetworkDriveReconnector | no source, but trivial — see section 5 |
| Update Control | no source |
| HTPCInfo TVServer Monitor | no source, superseded by HTPCInfo 2.x |

### 7.2 The external service is gone

| Plugin | Dead dependency | Outlook |
|---|---|---|
| MyVideoRedo | VideoReDo as a product was discontinued | no business case left |
| WTV Organizer | TheTVDB **v1** API shut down | would need a v4 rewrite on top of the missing source |
| RadioTime | `radiotime.com` gone | TuneIn OPDL still answers, so a port is possible |
| World Weather / World Weather Lite | Yahoo, MSN, Weather Underground, Weather2, PreviMeteo all dead | needs new providers |
| World Places | Micropolis webcam API gone | replacement source needed |
| My Anime 3 | Shoko API, repository archived, TheTVDB v1 | rewrite against Shoko v5 + TVDB v4 |
| BrowseTheWeb | GeckoFX 45 / XULRunner is 32-bit only | rewrite on WebView2 |
| Clickfinder ProgramGuide | Clickfinder itself is alive, but the data is read through **Jet OLEDB 4.0**, which exists only as 32-bit | needs a new MDB reader (ACE or a managed one) |

### 7.3 Blocked by 32-bit native code inside the MediaPortal process

| Plugin | Native blocker | Can it be solved? |
|---|---|---|
| My Films | MediaInfo x86, MTN/ffmpeg 55 x86, 12 projects | only as a rewrite, not economic |
| Burner | `madlldlib.dll`, `MediaInfo.dll` in-process, 12 Cygwin DLLs | no — would need all natives rebuilt |
| mvCentral | shipped `MediaInfo.dll` x86 | replace with MediaPortal's own x64 MediaInfo, then M |
| CECRemote | `libcec.dll` + `LibCecSharp` x86; no official x64 binaries | possible but needs a C++/CLI build of libcec plus hardware |
| AtmoLight | SlimDX 4.0.13.43 x86 for fullscreen capture | port to SharpDX, then M |

---

## 8. Summary

| Category | Count |
|---|---|
| Skins running on 1.39 | 7 (5 ported here, 2 shipped with MediaPortal) |
| Skins dead / no source | 34 |
| Plugins running on 1.39 | 26 (22 with published release) |
| Plugins building, runtime test open | 9 |
| Plugins needing no port | 5 |
| Plugins portable with S | 10 |
| Plugins portable with M | 6 |
| Plugins blocked (no source / dead service / 32-bit native) | 15 |

Realistic target: **56 plugins and 7 skins** on 1.39 x86 + x64 with the work
outlined above. Everything in section 7 needs a decision — rebuild or retire —
rather than a port.

---

## 9. How the status was verified

* Every listed plugin was built with MSBuild against the MediaPortal **1.39**
  reference assemblies (`Core.dll`, `Utils.dll`, `Databases.dll`,
  `Common.Utils.dll`, `Dialogs.dll`, TV server assemblies), target framework
  4.7.2, `Platform=AnyCPU`.
* Runtime proof: two portable 1.39 clients (x86 and x64) were assembled from the
  official setups, each plugin installed, loaded and checked in
  `MediaPortal.log` (`PluginManager` lines, window routes, type errors).
* Packages were validated structurally (`Sections`, `UniqueFileList`,
  `PlatformCompatibility`) and installed headless through MpeCore before release.
* Skins were checked with a static auditor (window IDs, fonts, imports,
  textures) and started in both clients.
* Native dependencies were identified from the PE headers of the shipped
  libraries (`Machine`, `ILONLY`, `32BITREQUIRED`), not from documentation.

Questions, corrections, requests: open an issue in any of the repositories linked
above.
