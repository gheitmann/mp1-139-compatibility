# P0 dependency findings

Generated from manifest evidence (audit/scratch/gen_p0_docs.py).

| Package | Category | Missing assemblies | Candidate providing package(s) | Unresolved |
|---|---|---|---|---|
| Avallanche | missing-dependency | Cornerstone, MovingPictures, MP-TVSeries | MovingPictures, mvCentral | MP |
| Avalon | missing-dependency | Cornerstone, MovingPictures, MP-TVSeries, MyFilms, OnlineVideos | MovingPictures, mvCentral | - |
| CentralizedDatabase | missing-dependency | Cornerstone, MovingPictures, MP-TVSeries | MovingPictures, mvCentral | MP |
| DownloadCentral | missing-dependency | Cornerstone, MovingPictures, MP-TVSeries | MovingPictures, mvCentral | MP |
| FanartHandler | missing-dependency | Cornerstone, LatestMediaHandler, MovingPictures, MP-TVSeries, MyFilms | MovingPictures, MyFilms, mvCentral | MP |
| FileExplorer | missing-dependency | Cornerstone, MovingPictures, MP-TVSeries | MovingPictures, mvCentral | MP |
| IMDbPlus | missing-dependency | Cornerstone, MovingPictures, MPEIPlugin | MPEIPlugin, MovingPictures, mvCentral | - |
| LatestMediaHandler | missing-dependency | ArgusTV.DataContracts, Cornerstone, MovingPictures | MovingPictures, mvCentral | ArgusTV.DataContracts |
| MP-TVSeries | missing-dependency | SubCentral, Trailers, TraktAPI, TraktPlugin | SubCentral, Trailers, Trakt | - |
| Mustayaluca | external-dependency | MP-TVSeries, OnlineVideos, SMPCheckSum, WindowPlugins | - | - |
| MyFilms | missing-dependency | OnlineVideos, OnlineVideos.MediaPortal1, SubCentral, TraktPlugin | MyLyrics, Trakt | OnlineVideos |
| MyTorrents | missing-dependency | MP-TVSeries, TraktAPI | Trakt | MP |
| SubCentral | missing-dependency | Cornerstone, MovingPictures, MP-TVSeries, MyFilms | MovingPictures, MyFilms | MP |
| Trailers | missing-dependency | MovingPictures, MP-TVSeries, MyFilms, OnlineVideos, OnlineVideos.MediaPortal1 | MovingPictures, MyFilms | MP, OnlineVideos, OnlineVideos.MediaPortal1 |
| Trakt | missing-dependency | ArgusTV.DataContracts, MovingPictures, MP-TVSeries, MyFilms | MovingPictures, MyFilms | ArgusTV.DataContracts, MP |
| WatchedSynchronizer | external-dependency | MP-TVSeries | - | MP |
| WifiRemote | missing-dependency | Cornerstone, MovingPictures, MP-TVSeries | MovingPictures, mvCentral | MP |

Total P0 failures: 17
