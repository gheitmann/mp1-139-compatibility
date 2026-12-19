# P0 failures and missing dependencies

Generated from manifest evidence (audit/scratch/gen_p0_docs.py). P0 = clean 1.39 x64/x86 target; a missing third-party plugin dependency is a packaging finding (declare/bundle dependency or exclude optional reference).

| Package | Missing assemblies / reason |
|---|---|
| Avallanche | Cornerstone, MovingPictures, MP-TVSeries |
| Avalon | Cornerstone, MovingPictures, MP-TVSeries, MyFilms, OnlineVideos |
| CentralizedDatabase | Cornerstone, MovingPictures, MP-TVSeries |
| DownloadCentral | Cornerstone, MovingPictures, MP-TVSeries |
| FanartHandler | Cornerstone, LatestMediaHandler, MovingPictures, MP-TVSeries, MyFilms |
| FileExplorer | Cornerstone, MovingPictures, MP-TVSeries |
| IMDbPlus | Cornerstone, MovingPictures, MPEIPlugin |
| LatestMediaHandler | ArgusTV.DataContracts, Cornerstone, MovingPictures |
| MP-TVSeries | SubCentral, Trailers, TraktAPI, TraktPlugin |
| Mustayaluca | MP-TVSeries, OnlineVideos, SMPCheckSum, WindowPlugins |
| MyFilms | OnlineVideos, OnlineVideos.MediaPortal1, SubCentral, TraktPlugin |
| MyTorrents | MP-TVSeries, TraktAPI |
| SubCentral | Cornerstone, MovingPictures, MP-TVSeries, MyFilms |
| Trailers | MovingPictures, MP-TVSeries, MyFilms, OnlineVideos, OnlineVideos.MediaPortal1 |
| Trakt | ArgusTV.DataContracts, MovingPictures, MP-TVSeries, MyFilms |
| WatchedSynchronizer | MP-TVSeries |
| WifiRemote | Cornerstone, MovingPictures, MP-TVSeries |

Total P0 failures: 17
