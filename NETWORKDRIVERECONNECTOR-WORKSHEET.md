# NetworkDriveReconnector 0.5 — Rebuild-Worksheet (MediaPortal 1.39)

## Ausgangslage

| | |
|---|---|
| Original | "Network Drive Reconnector" 0.5, FreakyJ, 07.01.2012 (MediaPortal Extensions, Plugins / System / Utilities), keine Quelle verfuegbar |
| Plan | Neubau (S): Prozess-Plugin, `WNetAddConnection2`, Konfiguration in `%Config%` |

## Umsetzung (Neubau, C#)

- `src/NetworkDriveReconnectorPlugin.cs`: `IPlugin` + `ISetupForm` (`GetHome` mit out-Parametern ergaenzt, weil 1.39 `ISetupForm.GetHome` verlangt — Compilerfehler CS0535 im ersten Build), `CompatibleVersion("1.39.0.0", "1.4.0.0")`; P/Invoke `WNetAddConnection2`/`WNetGetConnection` aus `mpr.dll`; Konfiguration `%Config%\NetworkDriveReconnector.xml`; Setup-Dialog (WinForms, `LETTER=Remote;User;Password`-Zeilen, Save / Reconnect now / Close), `Log.Info/Error` ueber `MediaPortal.GUI.Library.Log`.
- `NetworkDriveReconnector.csproj` (neu): .NET 4.7.2, AnyCPU, Referenzen Core/Utils/Common.Utils (1.39) + System.Windows.Forms/Drawing/Xml. Build ueber `mp-tools/build_plugin.py` x64/x86: 0 Fehler, 4/6 Warnungen, 13.312 B AnyCPU.

## Tests

| Lauf | Ergebnis |
|---|---|
| Build | 0 Fehler x64/x86 |
| x64 Client | `Plugin: '...\NetworkDriveReconnector.dll' / Version: 0.5.999.0`, `Begin starting`, `NetworkDriveReconnector: starting (MediaPortal 1.39 rebuild 0.5.999)`, Testmapping `Q=\\127.0.0.1\hermes_test` -> `failed (error 67)`, keine Exception |
| x86 Client | identisch |
| Paketinstall x64 | 2 Dateien geschrieben (DLL + MediaPortalExtension.xml), laedt/startet aus dem Paket |

Nicht geprueft: erfolgreicher Reconnect gegen eine existierende Freigabe mit Zugangsdaten (auf der Testmaschine nicht verfuegbar).

## Paket

`tools/build_template.py` (aus MPCleaner-Vorlage), MpeIndex `installable=1`, `tools/package.py` -> 1 Datei, 8.247 B, SHA-256
`cd4d89f303c3431554f5269ffa324693bcaa99c0980a2e529f433a7e6d2d1191`.
