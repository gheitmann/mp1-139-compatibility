# TV-Server-Plugin-Testrahmen (MediaPortal 1.39)

Rahmen zur Laufzeitpruefung von **TV-Server-Plugins** ohne die produktive TV-Server-Installation
oder die produktive Datenbank anzufassen.

## Aufbau

| Ort | Inhalt |
|---|---|
| `C:\OpenCode\runtime-tv-server\bin\` | Kopie des 1.39-TV-Server-Programmordners (`C:\Program Files\Team MediaPortal\MediaPortal TV Server`, 93 MB, unveraendertes Original) + `TvServerHost.exe` + `Gentle.config` (Kopie mit `Database=mptvdb_hermes_test`) |
| `C:\OpenCode\runtime-tv-server\Gentle.config` | zweite Kopie der Test-Gentle.config (Arbeitsverzeichnis) |
| `C:\OpenCode\runtime-tv-server\Plugins\` | zu testende TV-Server-Plugin-DLLs |
| `C:\OpenCode\runtime-tv-server\bin\tvshost.log` | Host-Protokoll |
| MariaDB `mptvdb_hermes_test` | Klon von `MpTvDb` (Schema + Daten, 30 Tabellen, ~5 MB) auf derselben lokalen MariaDB |
| `C:\OpenCode\mp-tools\tvsp\` | Quellen/Helfer: `TvServerHost.cs`, `tvdb_clone.cs`, `dbrun.cs`, `tvtest.py` |

Der Host ist ein eigener Konsolen-Prozess, **kein** `TvService.exe`:
er startet weder den Windows-Dienst noch den Remoting-Kanal 31456 der Produktivinstallation.
Die produktive TV Server (`TVService`, Port 31456) und `MpTvDb` werden nicht angefasst.

## Was der Host macht

1. Setzt das Arbeitsverzeichnis auf `bin\` (dort liegt die Test-`Gentle.config`; Gentle liest sie
   automatisch → alle DB-Zugriffe der Plugins gehen in `mptvdb_hermes_test`).
2. Registriert einen `ITvServerEvent`-Stub in `GlobalServiceProvider.Instance`.
3. Laedt die Plugin-DLL, listet `ITvServerPlugin`- und SetupTv-Typen, erzeugt eine Instanz und
   druckt `Name`/`Version`/`Author`/`MasterOnly`.
4. Ruft `Start(controller)` mit einem transparenteren `IController`-Proxy (`RealProxy`) auf, der
   jeden Aufruf protokolliert und Defaultwerte liefert.
5. Feuert optional synthetische Events (`--event ImportEpgPrograms`, ...) als `TvServerEventArgs`.
6. Wartet optional (`--wait ms`) und ruft `Stop()`.

## Bedienung

```bash
cd /c/OpenCode/mp-tools/tvsp
python tvtest.py --clone-db                              # Test-DB neu aus MpTvDb klonen
python tvtest.py TvWishListTV30.dll --stop              # Plugin in Plugins\, Start + Stop
python tvtest.py C:/Pfad/TvMovie++.dll --list           # nur Metadaten (Kopie nach Plugins\)
python tvtest.py MyPlugin.dll --event ImportEpgPrograms --wait 3000 --stop
```

SQL direkt gegen die Test-DB:

```bash
cd /c/OpenCode/runtime-tv-server/bin
../../mp-tools/tvsp/bin/dbrun.exe Gentle.config "SELECT COUNT(*) FROM program" 5
```

## Verifiziert (Stand 15.12.2026)

| Plugin | Ergebnis in Start(controller)/Stop() |
|---|---|
| TsBufferExtractor 0.6.2.0 | Start/Stop fehlerfrei, HTTP-Kanal **Port 9998** horchte waehrend `--wait` (netstat) |
| TvWishListTV30 1.4.5.0 | Start/Stop fehlerfrei; legte 8 `TvWishList_*`-Eintraege in `mptvdb_hermes_test.setting` an (DB-Zugriff ueber Gentle belegt) |
| TvMovie++ 1.7.0.84 | Start/Stop fehlerfrei |
| SchedulesDirectPluginTVE3 1.13.0.41 | Start/Stop fehlerfrei |
| TVServerKodi 1.25.0.143 | Start/Stop fehlerfrei |
| EpgCleaner 1.0.2.999 (Neubau) | Start/Stop + Event ImportEpgPrograms: 805 alte EPG-Zeilen + 1 verwaister Schedule geloescht, Zukunftstermin bleibt |
| ComSkipMonitored 1.0.0.999 (Neubau) | RecordingEnded-Event + Timer: Test-Double fakeskip.exe genau einmal mit Parametern gestartet, Queue leer, 2. Lauf uebersprungen (.txt) |


## Grenzen / Nebenwirkungen

- Kein echter TVServer-Dienst: TV-Karten, Aufnahmen, Streams, SetupTV-UI werden nicht getestet;
  Dienste, die `GlobalServiceProvider`-Services wie `ITvServerEvent` brauchen, bekommen den Stub.
- Plugins koennen ihre ueblichen Dateien unter `C:\ProgramData\Team MediaPortal\MediaPortal TV Server\...`
  schreiben (z.B. TvWishList-Daten); das betrifft nur Dateien, nicht Konfiguration der Produktivserver.
- `TvLibrary.Log.Log` (CommonLogger) ist im Host nicht initialisiert → Plugin-Logs landen im Host-Log
  (`tvshost.log`), nicht im TVService-Log.
- Native x86-Anteile (z.B. MTN) sind im x64-Host-Prozess nicht nutzbar.
