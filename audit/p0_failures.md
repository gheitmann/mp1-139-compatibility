# P0 failures and missing dependencies

Generated from manifest evidence. P0 = clean 1.39 x64/x86 target; a missing third-party plugin dependency is a packaging finding (declare/bundle dependency or exclude optional reference).

| Package | Missing assemblies / reason |
|---|---|
| AudioSwitcher | Microsoft.Threading.Tasks |
| Avallanche | Cornerstone, MP, MovingPictures |
| Avalon | Cornerstone |
| CECRemote | LibCecSharp |
| CentralizedDatabase | Cornerstone, MP, MovingPictures |
| ClickfinderProgramGuide | TvPlugin |
| ComSkipMonitored | TV-Server-only payload (test via runtime-tv-server) |
| DownloadCentral | Cornerstone, MP, MovingPictures |
| EpgCleaner | TV-Server-only payload (test via runtime-tv-server) |
| FanartHandler | Cornerstone, MP, MovingPictures, MyFilms |
| FileExplorer | Cornerstone, MP, MovingPictures |
| HTPCInfo | MediaPortalExtension.xml missing in package |
| IMDbPlus | Cornerstone, MPEIPlugin, MovingPictures |
| LatestMediaHandler | ArgusTV.DataContracts, Cornerstone, MovingPictures |
| MP-TVSeries | SubCentral, Trailers, TraktAPI, TraktPlugin |
| MPCleaner | MyFilms |
| Mustayaluca | MPE1 preflight: Mustayaluca-0.6.3.0-MP139.mpe1
  target mp_x64 (x64): 2193 package files
  target mp_x86 (x86): 2194 pac |
| MyFilms | GoogleTranslateAPI, OnlineVideos, TraktPlugin |
| MyTorrents | MP, TraktAPI |
| SubCentral | MP, MovingPictures, MyFilms |
| Trailers | MP, MovingPictures, MyFilms, OnlineVideos, OnlineVideos.MediaPortal1 |
| Trakt | ArgusTV.DataContracts, MP, MovingPictures, MyFilms |
| TsBufferExtractor | TV-Server-only payload (test via runtime-tv-server) |
| TV-Movie-EPG-Import-PP | TV-Server-only payload (test via runtime-tv-server) |
| WatchedSynchronizer | MP |
| WifiRemote | Cornerstone, MP, MovingPictures |

Total P0 failures: 26
