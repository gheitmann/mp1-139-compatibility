# P0 repair backlog - CLOSED/DEFERRED (17 open cases after MPCleaner/HTPCInfo/AudioSwitcher/CECRemote/TV Server fixes)

Status: closed for this audit pass. These packages remain P0 FAIL on a clean single-package target because of optional plugin/library dependencies; skins and package features must not be stripped to force PASS. Follow-up requires dependency bundling/version alignment or upstream plugin updates.

MyFilms 6.1.3.0 ships the previously missing GoogleTranslateAPI.dll 0.3.0.100 and relies on the MediaPortal.exe.config bindingRedirect for HtmlAgilityPack 1.4.9.0 -> 1.12.4.0; 4 optional plugin assemblies remain unresolved on a clean target (TraktPlugin, OnlineVideos, OnlineVideos.MediaPortal1, SubCentral) and the dependency-set preflight passes.

Avalon 1.5.3.2 / Mustayaluca 0.6.3.1: the WebBrowser plugin is fixed in both skin packages (Interop.SHDocVw.dll rebuilt as AnyCPU; Avalon also installs WebBrowser.dll to %Plugins%\windows, Mustayaluca installs the x86-only MustayalucaEditor.dll on x86 only). Clean clients: P1+P2+P3 pass x64+x86 (WebBrowser window 16002 renders). P0 stays fail only because of the bundled editor components (AvalonEditor: Cornerstone/MovingPictures/MP-TVSeries/OnlineVideos/MyFilms legacy references; MustayalucaEditor x86: SMPCheckSum/MP-TVSeries/OnlineVideos/WindowPlugins); the editors are kept and not stripped.

FileExplorer 1.7.0.999: P1+P2+P3+P4 pass x64+x86; P0 stays fail on the clean single-package target because File Explorer.dll references the optional plugin assemblies MP-TVSeries 4.5.1.764, MovingPictures 1.9.7.249 and Cornerstone 1.9.0.0 (all weak-named; with the dependency set present the preflight is PASS and the version differences resolve by simple name: MP-TVSeries 4.5.1.999, MovingPictures 1.9.0.1/1.9.0.2, Cornerstone 1.9.0.0).

MPCleaner is no longer in this list: 1.1.2.0 removed the MyFilms assembly reference, aligned per-architecture System.Data.SQLite references, and passes P0+P1 on clean x64/x86 clients.


Generated from manifest evidence. Every entry remains P0 FAIL until a rebuilt/released package passes clean preflight.

| Package | Category | Required port packages | Unresolved assemblies | First error |
|---|---|---|---|---|
| avallanche | missing-dependency | MovingPictures, mvCentral | MP | ERROR: [mp_x64] AvallancheEditor.dll (%Plugins%\Process\AvallancheEditor.dll) -> missing assembly Cornerstone 1.2.3.1329 |
| avalon | editor-component | MovingPictures, mvCentral | - | ERROR: [mp_x64] AvalonEditor.dll (%Plugins%\process\AvalonEditor.dll) -> missing assembly Cornerstone 1.2.3.1329 |
| cecremote | external-dependency | - | LibCecSharp | ERROR: [mp_x86] CECRemote.dll (%Plugins%\process\CECRemote.dll) -> missing assembly LibCecSharp 7.1.1.0 |
| centralizeddatabase | missing-dependency | MovingPictures, mvCentral | MP | ERROR: [mp_x64] CentralizedDatabase.dll (%Plugins%\Windows\CentralizedDatabase.dll) -> missing assembly Cornerstone 1.9.0.0 |
| downloadcentral | missing-dependency | MovingPictures, mvCentral | MP | ERROR: [mp_x64] dlCentral.dll (%Plugins%\Windows\dlCentral.dll) -> missing assembly Cornerstone 1.9.0.0 |
| fanarthandler | missing-dependency | MovingPictures, MyFilms, mvCentral | MP | ERROR: [mp_x64] FanartHandler.dll references strong-named CSScriptLibrary 3.30.5.2, found version 3.30.7.1 at CSScriptLibrary.dll |
| fileexplorer | missing-dependency | MovingPictures, mvCentral | MP | ERROR: [mp_x64] File Explorer.dll (%Plugins%\Windows\File Explorer.dll) -> missing assembly MP-TVSeries 4.5.1.764 |
| imdbplus | missing-dependency | MPEIPlugin, MovingPictures, mvCentral | - | ERROR: [mp_x64] IMDb+.dll (%Plugins%\Windows\IMDb+.dll) -> missing assembly MovingPictures 1.2.3.1317 |
| latestmediahandler | missing-dependency | MovingPictures, mvCentral | ArgusTV.DataContracts | ERROR: [mp_x64] LatestMediaHandler.dll (%Base%\plugins\process\LatestMediaHandler.dll) -> missing assembly ArgusTV.DataContracts 2.3.0.0 |
| mp_tvseries | missing-dependency | SubCentral, Trailers, Trakt | - | ERROR: [mp_x64] MP-TVSeries.dll (%Plugins%\Windows\MP-TVSeries.dll) -> missing assembly TraktAPI 1.0.0.5 |
| mustayaluca | editor-component | - | - | ERROR: [mp_x86] MustayalucaEditor.dll (%Plugins%\process\MustayalucaEditor.dll) -> missing assembly SMPCheckSum 2.1.2.3366 |
| myfilms | missing-dependency | MyLyrics, Trakt | OnlineVideos | ERROR: [mp_x64] MyFilms.dll (%Plugins%\Windows\MyFilms.dll) -> missing assembly TraktPlugin 5.6.0.0 |
| mytorrents | missing-dependency | Trakt | MP | ERROR: [mp_x64] MyTorrents.dll (%Plugins%\windows\MyTorrents.dll) -> missing assembly TraktAPI 1.0.0.5 |
| subcentral | missing-dependency | MovingPictures, MyFilms | MP | ERROR: [mp_x64] SubCentral.dll (%Plugins%\Windows\SubCentral.dll) -> missing assembly MyFilms 5.0.1.899 |
| trailers | missing-dependency | MovingPictures, MyFilms | MP, OnlineVideos, OnlineVideos.MediaPortal1 | ERROR: [mp_x64] Trailers.dll (%Plugins%\Windows\Trailers.dll) -> missing assembly MovingPictures 1.9.7.214 |
| trakt | missing-dependency | MovingPictures, MyFilms | ArgusTV.DataContracts, MP | ERROR: [mp_x64] TraktPlugin.dll (%Plugins%\Windows\TraktPlugin.dll) -> missing assembly MovingPictures 1.8.3.0 |
| watchedsynchronizer | external-dependency | - | MP | ERROR: [mp_x64] WatchedSynchronizer.dll (%Plugins%\process\WatchedSynchronizer.dll) -> missing assembly MP-TVSeries 4.5.1.999 |
| wifiremote | missing-dependency | MovingPictures, mvCentral | MP | ERROR: [mp_x64] WifiRemote.dll (%Base%\plugins\process\WifiRemote.dll) -> missing assembly MP-TVSeries 4.4.0.0 |
