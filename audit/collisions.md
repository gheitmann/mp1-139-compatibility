# 1.39 package collision report
Generated: 2026-12-17T10:11:43  
Packages: 97  
File entries: 25249  
- destinations written by more than one package: **76**
- destinations with **different content** from different packages: **24**
- architecture/condition-dependent variants within one package: **6**
- identical-content duplicates: **46**

## Content conflicts
| Destination | Packages / condition / sha256 |
|---|---|
| `%base%/extension_settings.xml` | `AtmoLight` [None] `1b860172886e` (21727 B)<br>`IMDbPlus` [None] `264b4f7beb04` (2691 B)<br>`MPEIPlugin` [None] `dfa6354bc126` (1340 B)<br>`RadioTime` [None] `a943136d2b01` (1434 B) |
| `%base%/subtitledownloaders/sratim.dll` | `HebrewSubtitleDownloader` [None] `73ac1cbf1c7b` (20992 B)<br>`SubCentral` [None] `31600a268dd8` (18432 B) |
| `%base%/subtitledownloaders/subscenterorg.dll` | `HebrewSubtitleDownloader` [None] `34b58ff76833` (23040 B)<br>`SubCentral` [None] `c4674f6c3fbd` (17920 B) |
| `%plugins%/windows/cornerstone.dll` | `MovingPictures` [None] `4a7b601ce320` (773120 B)<br>`mvCentral` [None] `b25af7c15c13` (257536 B) |
| `%plugins%/windows/cornerstone.mp.dll` | `MovingPictures` [None] `ab7b167392d8` (28160 B)<br>`mvCentral` [None] `c99285daaaf8` (28160 B) |
| `%plugins%/windows/subtitledownloader.dll` | `HebrewSubtitleDownloader` [None] `3f5113a0a223` (976896 B)<br>`SubCentral` [None] `c85cbda7fb5a` (775168 B) |
| `%skin%/apollo/bingimage.xml` | `Apollo` [None] `793a5bc8d7f1` (5551 B)<br>`BingImage` [None] `80d6eb8a0b5b` (2551 B) |
| `%skin%/apollo/htpcinfo.xml` | `Apollo` [None] `3aeb36385bd0` (6920 B)<br>`HTPCInfo` [None] `bd00aa2aa79c` (19026 B) |
| `%skin%/apollo/showtimesgui.xml` | `Apollo` [None] `bd9a8ce450ce` (11512 B)<br>`ShowTimes` [None] `10ad410516fd` (6623 B) |
| `%skin%/apollo/themes/darkness/showtimesgui.xml` | `Apollo` [None] `2ef64e292fa8` (10639 B)<br>`ShowTimes` [None] `10ad410516fd` (6623 B) |
| `%skin%/apollo/wikipedia.xml` | `Apollo` [None] `e0e1e9156254` (4495 B)<br>`GUIWikipedia` [None] `0fa35ff78d31` (4541 B) |
| `%skin%/apollo/worldnews.xml` | `Apollo` [None] `ad08893ae2bb` (12591 B)<br>`WorldNews` [None] `29525a937fc3` (7704 B) |
| `%skin%/backdrop/showtimesgui.xml` | `Backdrop` [None] `eb67bc2f5ba5` (7316 B)<br>`ShowTimes` [None] `42ad9fb369fd` (6623 B) |
| `%skin%/backdrop/sleepcontrol.xml` | `Backdrop` [None] `98186b56cb3e` (13046 B)<br>`SleepControl` [None] `ec1db1447ee1` (1577 B) |
| `%skin%/backdrop/wikipedia.xml` | `Backdrop` [None] `936cc0e56dcc` (12661 B)<br>`GUIWikipedia` [None] `642015151395` (12665 B) |
| `%skin%/streamedmp/mvcentral.playlist.xml` | `mvCentral` [None] `986fb37910a0` (20555 B)<br>`StreamedMP` [None] `e159d7d61f4e` (20374 B) |
| `%skin%/streamedmp/mvcentral.xml` | `mvCentral` [None] `332aaed9482e` (57979 B)<br>`StreamedMP` [None] `36764509696f` (57617 B) |
| `%skin%/streamedmp/tvseries.artworkchooser.panels.xml` | `MP-TVSeries` [None] `b5324df5c729` (6856 B)<br>`StreamedMP` [None] `64971110d5f8` (6889 B) |
| `%skin%/titan/media/hover_subcentral.png` | `DownloadCentral` [None] `1618e3032363` (136459 B)<br>`TitanExtended` [None] `73207689e953` (232610 B) |
| `%skin%/titan/media/starblue_rating.png` | `MovingPictures` [None] `85bc782001a9` (1547 B)<br>`Trakt` [None] `f5aaf17b306a` (722 B) |
| `%skin%/titan/movingpictures.hiddenmenu.xml` | `DownloadCentral` [None] `33b3af19b931` (4661 B)<br>`MovingPictures` [None] `188de9da85a9` (14146 B) |
| `%skin%/titan/powercontrol.xml` | `PowerControl` [None] `5d7c00631655` (1643 B)<br>`TitanExtended` [None] `ca66877adc88` (1118 B) |
| `%skin%/titan/sleepcontrol.xml` | `SleepControl` [None] `9b9140c57d09` (1643 B)<br>`TitanExtended` [None] `5732b2cef7ff` (7850 B) |
| `%skin%/titan/tvseries.hiddenmenu.xml` | `DownloadCentral` [None] `d272374ba565` (5397 B)<br>`MP-TVSeries` [None] `e2cc1bec413b` (13361 B) |

## Identical-content overlaps
| Destination | Packages |
|---|---|
| `%plugins%/process/skintranslations.dll` | Avalon, Mustayaluca, Xtreme |
| `%base%/interop.shdocvw.dll` | Avalon, Mustayaluca |
| `%base%/microsoft.mshtml.dll` | Avalon, Mustayaluca |
| `%base%/subtitledownloaders/subscenterorg.xml` | HebrewSubtitleDownloader, SubCentral |
| `%fonts%/avalontypelight.ttf` | Ares, Avalon |
| `%plugins%/process/system.data.sqlite.dll` | DVDArt Plugin, MPSync |
| `%skin%/default/dialogmultiselect.xml` | IMDbPlus, SubCentral |
| `%skin%/defaultwide/dialogmultiselect.xml` | IMDbPlus, SubCentral |
| `%skin%/streamedmp/dialogmvmultiselect.xml` | StreamedMP, mvCentral |
| `%skin%/streamedmp/media/darkwithboarder.png` | StreamedMP, mvCentral |
| `%skin%/streamedmp/media/defaultartist.png` | StreamedMP, mvCentral |
| `%skin%/streamedmp/media/defaultartistbig.png` | StreamedMP, mvCentral |
| `%skin%/streamedmp/media/defaultgenre.png` | StreamedMP, mvCentral |
| `%skin%/streamedmp/media/hover_mvcentral.png` | StreamedMP, mvCentral |
| `%skin%/streamedmp/media/missing_coverart2.png` | StreamedMP, mvCentral |
| `%skin%/streamedmp/media/mvcsmartdj.jpg` | StreamedMP, mvCentral |
| `%skin%/streamedmp/media/thumb_mask2.png` | StreamedMP, mvCentral |
| `%skin%/streamedmp/mvcentral.playstart.xml` | StreamedMP, mvCentral |
| `%skin%/streamedmp/mvcentral.smartdj.selected.fanart.xml` | StreamedMP, mvCentral |
| `%skin%/streamedmp/mvcentral.smartdj.xml` | StreamedMP, mvCentral |
| `%skin%/streamedmp/mvcentral.statsandinfo.xml` | StreamedMP, mvCentral |
| `%skin%/streamedmp/tvseries.artworkchooser.banners.xml` | MP-TVSeries, StreamedMP |
| `%skin%/streamedmp/tvseries.artworkchooser.posters.xml` | MP-TVSeries, StreamedMP |
| `%skin%/streamedmp/tvseries.artworkchooser.xml` | MP-TVSeries, StreamedMP |
| `%skin%/streamedmp/videofullscreen.xml` | StreamedMP, mvCentral |
| `%skin%/streamedmp/videoosd.xml` | StreamedMP, mvCentral |
| `%skin%/titan/media/basichome_button_trakt.png` | TitanExtended, Trakt |
| `%skin%/titan/media/hover_clickfinderprogramguide.png` | ClickfinderProgramGuide, TitanExtended |
| `%skin%/titan/media/hover_moving pictures.png` | MovingPictures, TitanExtended |
| `%skin%/titan/media/hover_my tv series.png` | MP-TVSeries, TitanExtended |
| `%skin%/titan/media/hover_trakt.png` | TitanExtended, Trakt |
| `%skin%/titan/media/panel_myfilms_menu.png` | MovingPictures, TitanExtended |
| `%skin%/titan/media/rated1.png` | MP-TVSeries, MovingPictures |
| `%skin%/titan/media/rated10.png` | MP-TVSeries, MovingPictures |
| `%skin%/titan/media/rated2.png` | MP-TVSeries, MovingPictures |
| `%skin%/titan/media/rated3.png` | MP-TVSeries, MovingPictures |
| `%skin%/titan/media/rated4.png` | MP-TVSeries, MovingPictures |
| `%skin%/titan/media/rated5.png` | MP-TVSeries, MovingPictures |
| `%skin%/titan/media/rated6.png` | MP-TVSeries, MovingPictures |
| `%skin%/titan/media/rated7.png` | MP-TVSeries, MovingPictures |
| `%skin%/titan/media/rated8.png` | MP-TVSeries, MovingPictures |
| `%skin%/titan/media/rated9.png` | MP-TVSeries, MovingPictures |
| `%skin%/titan/media/starblack_rating.png` | MovingPictures, Trakt |
| `%skin%/titan/sounds/dice.snd` | Frustration, Yahtzee |
| `%skin%/titan/sounds/tick.wav` | Frustration, Yahtzee |
| `%base%/mp-tvseries-configuration.exe` | MP-TVSeries |

## Stock 1.39 skin overwrite scan (2026-12-19)

Every package payload under `%Skin%\Titan\...` / `%Skin%\DefaultWideHD\...`
was compared by SHA-256 with the same path in the clean 1.39 stock skins
(`audit/scratch/scan_stock_overwrites.py`, result `audit/stock_overwrites.json`).
13 packages write files whose path exists in a stock skin; none overwrites a
core stock file (`references.xml`, `fonts.xml`, `settings.xml`,
`settings.menu.xml`, Basic Home XML). Remaining differing files are plugin-owned
window XML/art (wikipedia.xml, WorldNews.xml, mvCentral.xml,
mvCentral.Playlist.xml, mytvFullScreen.xml, mytvhomeServer.xml,
ShowTimesGUI.xml, MyHexxagon.xml + Hexxagon art, MP-TVSeries certification art,
MPEIPlugin hover_extensions.png, SubCentral/DownloadCentral subtitle art) and a
style-only variant of the shared `Titan/DialogMultiSelect.xml` in Trakt 6.0.7.999
(same window id 2100 and same 7 control ids/types as stock, only colours and
positions differ). MovingPictures 1.9.0.2 and TitanExtended 5.0.1.7 no longer
appear in the scan.
