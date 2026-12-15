# My Films (MyFilms 6.1.2) — Port-Worksheet (MediaPortal 1.39) — Stand: Intake/Build-Start

## Quelle

| | |
|---|---|
| Repo | `github.com/GuzziMP/my-films` (Export von code.google.com/p/my-films), letzter Push 2017-10-08, HEAD `b14a9aa` |
| Klon | `C:\OpenCode\MyFilms` (depth 1, 199 MB) |
| Hauptprojekt | `MyFilms/MyFilmsPlugin.csproj` -> `MyFilms.dll`, OutputType Library, 89 `.cs`-Dateien, alt `PlatformTarget x86`, .NET 4.0 |
| Abhaengigkeiten | Core/Utils/Databases/Common.Utils/Dialogs/DirectShowLib/RemotePlugins (MP), **OnlineVideos** (1.6.1), **OnlineVideos.MediaPortal1**, **SubCentral** (1.2.2), **TraktPlugin** (3.1.0), NLog 4.0/4.2.3, Microsoft.Win32.TaskScheduler 6.2, COMReference `IWshRuntimeLibrary`, ProjectReference `..\Grabber\Grabber.csproj` |
| NuGet (packages.config) | MyFilms: ilmerge 2.14.1208, NLog 4.2.3 — Grabber: HtmlAgilityPack 1.4.9, MediaInfo 0.7.72, NLog 4.2.3, RestSharp 105.2.3, TMDbLib 0.7.7 |

## Bisher erledigt (Build-Infrastruktur)

1. NuGet-Restore des alten `.nuget\NuGet.targets` scheiterte (MSB3073, kein Feed/kein NuGet.exe) -> in allen csproj `RestorePackages=false`, `NuGet.targets`-Import entfernt, `PreBuildEvent` (subwcrev) auf `echo skip`.
2. Referenz-Frameworks aller csproj (`v4.0`/`v3.5`) auf `v4.7.2` gehoben (sonst MSB3644 wegen fehlender .NET-4.0-Verweisassemblys).
3. `Properties\VersionInfo.cs` (von subwcrev erzeugt) in `Build-All`, `Grabber`, `Grabber_Interface`, `Grabber_Interface_New`, `Grabber_Plugin`, `MyFilms` angelegt: `[assembly: System.Reflection.AssemblyVersion("6.1.2.999")]`.
4. Fehlende NuGet-Pakete nach `C:\OpenCode\MyFilms\packages\` geholt: HtmlAgilityPack 1.4.9, NLog 4.2.3, RestSharp 105.2.3, TMDbLib 0.7.7 (nuget.org), **MediaInfo 0.7.72** (nicht auf nuget.org -> MyGet-Feed `mediaportal`: `https://www.myget.org/F/mediaportal/api/v3/flatcontainer/mediainfo/0.7.72/mediainfo.0.7.72.nupkg`).
5. `Grabber` (ProjectReference) baut jetzt (DLLs in `Grabber\bin\Release`), d. h. `build_plugin.py ... x64 AnyCPU` kommt bis zum Projekt MyFilms.

## Aktueller Blocker

`error MSB3091: "AxImp.exe" wurde nicht gefunden ... Microsoft Windows SDK nicht installiert` — die `COMReference Include="IWshRuntimeLibrary"` (COM-Wrapper, `tlbimp`/`AxImp`) braucht das Windows SDK. Kandidaten fuer die Loesung:
- COMReference durch dynamisches COM (`Type.GetTypeFromProgID("WScript.Shell")`) oder `Interop.IWshRuntimeLibrary` ersetzen, falls der Gebrauch klein ist (nur Shell-Link-Erstellung),
- sonst `tlbimp` aus einem vorhandenen SDK/Netz nachziehen.

## Offene naechste Schritte

1. `IWshRuntimeLibrary`-Blocker loesen (siehe oben).
2. Referenzen auf 1.39 umbiegen: `Dialogs`, `Core`, `Utils`, `Databases`, `Common.Utils`, `DirectShowLib`, `RemotePlugins` (1.39); **OnlineVideos / OnlineVideos.MediaPortal1** (aus unserem 1.39-OnlineVideos-Port bzw. NuGet), **SubCentral** (unser 1.39-Port 1.2.7.999), **TraktPlugin** (unser 1.39-Port 6.0.7.999), NLog 4.2.3 aus packages.
3. Plattform: `x86` -> `AnyCPU`; x64-Testclient (API-Umbau pruefen). Native MTN/ffmpeg-x86-Pfade, falls referenziert, in x64-Prozess absichern.
4. Laufzeittest x86/x64 im portable Client, dann Paket (xmp2/Update.xml im `Installer\`-Ordner pruefen), Repo/Release, Liste/Wiki.

## Referenzen fuer den naechsten Lauf

- Bauversuch-Kommando: `python build_plugin.py "C:/OpenCode/MyFilms" "MyFilms/MyFilmsPlugin.csproj" x64 AnyCPU` (Log `%TEMP%\myfilms_build7.log`, letzte Meldung MSB3091 AxImp.exe).
- Helfer: `mp-tools/myfilms_prep.py` (NuGet/PreBuild/VersionInfo).
