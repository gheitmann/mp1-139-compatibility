# Replacement assessment for retired external services (sections 7.2 and 7.3)

Reviewed 2026-12-24 against the current MediaPortal 1.39 port set. Five plugins with a running replacement now sit in section 7.2; the remaining 16 stay in section 7.3. Status values:

- **already available** - a maintained 1.39 port replaces the lost service; use that instead of a new port.
- **candidate** - a current public service/protocol exists; the plugin needs a new client or a new implementation (source status noted).
- **no replacement** - the service is closed or DRM/API locked; only an external app/browser or a different public-content plugin is sensible.

| # | Plugin | Status | Replacement / route | Notes |
|---:|---|---|---|---|
| 1 | BBC Weather | already available | [World Weather 1.3.2.999](https://github.com/gheitmann/WorldWeather/releases/tag/v1.3.2.999) | Open-Meteo default, optional OpenWeatherMap key; current weather, hourly and forecast. |
| 2 | BrowseTheWeb | candidate | WebView2 (Chromium/Edge WebView2 runtime) embedded browser | Source is at [doskabouter/BrowseTheWeb](https://github.com/doskabouter/BrowseTheWeb); current code embeds GeckoFX 45 (x86-only). WebView2 WinForms control plus script/navigation shim is the concrete migration path. |
| 3 | Flash Games | candidate | [Ruffle](https://ruffle.rs/) Flash emulator (browser or standalone) | Game menu can open Ruffle content instead of retired Flash/Unity Web Player; archived Google Code source exists. Unity Web Player games have no equivalent. |
| 4 | Google Calendars | candidate | Standard iCalendar (`.ics`) subscription URL | Google Calendar still exposes secret iCal URLs; read-only ICS feed needs no OAuth. No source found; a small ICS reader window plugin is required. |
| 5 | HeadWeb | no replacement | OnlineVideos for public streams; otherwise external browser | HeadWeb rental store and API are closed; source exists but cannot be revived without a store. |
| 6 | Mein Kinoprgramm | no replacement | Public cinema website/API via a new listings plugin | No source and no maintained free German cinema showtime feed found in the repository; needs a new scraper/provider. |
| 7 | museMote Server for iPad | already available | [WifiRemote 0.8.5.2026](https://github.com/gheitmann/WifiRemote) | Running 1.39 port provides network remote-control API and clients; the original iPad companion app is gone. |
| 8 | My Anime 2 | already available | [My Anime 3 3.7.2.999](https://github.com/gheitmann/MyAnime3) | Running 1.39 port; requires a Shoko Server instance. Replaces the abandoned My Anime 2 rather than porting it. |
| 9 | My Netflix | no replacement | External Edge/Netflix app or browser | Instant-view/queue API retired and streaming is DRM protected; no plugin API path. |
| 10 | MyPlexMedia | candidate | Current Plex API or Jellyfin API | Legacy Plex library XML flow is retired; no source found, so a new client plugin would be needed (or use Plex/Jellyfin in a browser). |
| 11 | MyVideoRedo | candidate | FFmpeg / LosslessCut for cut-and-remux workflow | [bpohvoodoo/MPVideoRedo5](https://github.com/bpohvoodoo/MPVideoRedo5) source exists; replace VideoReDo launch/API with FFmpeg/LosslessCut command integration. |
| 12 | NetflixAlpha | no replacement | External Edge/Netflix app or browser | Netflix API closed, project site gone, DRM playback; no viable in-client plugin path. |
| 13 | Netflix Wrapper | no replacement | External Edge/Netflix app or browser; OnlineVideos for public streams | Repository is empty; DRM/HTML path gone. |
| 14 | OnDemand | candidate (partial) | OnlineVideos for public catch-up streams | SVN source exists; UK broadcaster Silverlight/DRM streams cannot be embedded; public non-DRM catch-up content can be covered by OnlineVideos site definitions. |
| 15 | Online photos&friends | candidate | Self-hosted Immich or PhotoPrism API / modern OAuth photo APIs | SVN source exists; Hi5, PicasaWeb, Facebook and Flickr legacy endpoints are gone. Immich/PhotoPrism are practical local-first targets. |
| 16 | Pandora MusicBox | candidate (partial) | [RadioTime 0.7.1.999](https://github.com/gheitmann/RadioTime/releases/tag/v0.7.1.999) or OnlineVideos | No official Pandora API; TuneIn/RadioTime replaces live-radio use, YouTube/OnlineVideos covers music-video browsing. |
| 17 | Stocks & Indices (deprecated) | candidate | Stooq CSV or Yahoo Finance chart/quote API | Finance feeds retired; no source found; small new quote client/parser needed. |
| 18 | TV Server Thumbnailer Script | candidate | TheTVDB v4 API or TMDB API plus fanart.tv | Old TheTVDB v1 helper; no source found; rewrite as a configurable post-recording script. |
| 19 | Videoload Plugin (German only) | no replacement | OnlineVideos for public streaming | Videoload.de store is closed and DRM service gone; SVN source exists but no endpoint to target. |
| 20 | Youtube.Fm | already available | [OnlineVideos 2.9.2](https://github.com/MediaPortal/mp-onlinevideos2) with YouTube site definition | OnlineVideos is running on 1.39; YouTube Data API v2 in Youtube.Fm is retired. The old GData source mirror is not required unless YouTube-specific UI is rebuilt on Data API v3. |
| 21 | yrWeather | already available | MET Norway Locationforecast 2.0 or World Weather 1.3.2.999 | Same provider family as yr.no; World Weather already implements Open-Meteo/OpenWeatherMap and runs on 1.39. No yrWeather source found. |

## Immediate outcomes

- Five entries have an **already available** running replacement: BBC Weather, museMote, My Anime 2, Youtube.Fm, yrWeather.
- Ten entries have a **concrete candidate** protocol/API for a future rewrite: BrowseTheWeb, Flash Games, Google Calendars, MyPlexMedia, MyVideoRedo, OnDemand (partial), Online photos&friends, Pandora (partial), Stocks, TV Server Thumbnailer Script.
- Five entries have **no service replacement**: HeadWeb, Mein Kinoprgramm, My Netflix, NetflixAlpha, Netflix Wrapper, Videoload Plugin.
- No plugin package is re-enabled with a dead endpoint; this assessment replaces dead-service claims with an explicit, maintainable route.
