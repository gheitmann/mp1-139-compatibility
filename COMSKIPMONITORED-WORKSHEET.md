# ComSkip Monitored — Rebuild-Worksheet (MediaPortal 1.39 TV Server)

## Ausgangslage

| | |
|---|---|
| Original | "ComSkip Monitored", johns11, 19.08.2013, Plugins / Other, ohne Versionsnummer, keine Quelle verfuegbar |
| Forum | https://forum.team-mediaportal.com/threads/comskipmonitored-tvserver-plugin.107127 |
| Plan | Neubau (S): ITvServerPlugin, RecordingEnded-Hook + Timer, Queue-Datei, Process.Start(comskip) |

## Umsetzung (C#)

- `src/ComSkipMonitoredPlugin.cs`: `ITvServerPlugin` (Name "ComSkip Monitored", Version 1.0.0.999, MasterOnly=true, Setup-Sektion).
  Start abonniert `ITvServerEvent` und startet einen 1-s-Timer; RecordingEnded-Handler reiht nur ein (Busy-Guard per Interlocked),
  Timer-Worker liest Einstellungen aus der Setting-Tabelle (`ComSkipMonitored_Enabled`, `_ScanDatabase`, `_ComskipExe`, `_Parameters`,
  `_IntervalSeconds`, `_QueueFile`), scannt `Recording.ListAll()` (isRecording=0, Datei existiert, kein `.txt`, nicht in Queue),
  schreibt Pfade in die Queue-Datei und startet fuer jeden Eintrag `comskip.exe <Parameter> "<Datei>"` (Process.Start, WaitForExit 300 s).
  Erfolgreiche Eintraege werden aus der Queue entfernt; fehlende Dateien verworfen. Log: `...\log\ComSkipMonitored.log`.
- `src/ComSkipMonitoredSetup.cs`: `SetupTv.SectionSettings` mit Enabled/ScanDatabase-Checkboxen, Comskip-Pfad, Parameter, Intervall.
- Build: MSBuild 18, .NET 4.7.2, AnyCPU -> 0 Fehler, `ComSkipMonitored.dll` 15.872 B.

## Tests (TV-Server-Testrahmen, Comskip durch `test/fakeskip.cs` ersetzt)

| Schritt | Ergebnis |
|---|---|
| DB-Klon | `mptvdb_hermes_test`, `recording` 72 Zeilen (fileName auf nicht existierende Pfade umgestellt) + Testzeile `HERMES_COMSKIP_TEST` auf `test-comskip/fake_recording.ts` |
| Einstellungen | 6 Zeilen `ComSkipMonitored_*` in `setting` (Fakeskip-Pfad, Queue-Datei, Intervall 1 s, Parameter `--test-param`) |
| Host-Lauf 1 | `RecordingEnded` -> `queued for comskip ...`; Timer -> `running comskip: ".../fakeskip.exe" --test-param ".../fake_recording.ts"` **genau einmal**, exit 0, `comskip finished ok`, Queue leer, `fakeskip.out` mit Argumenten, `.txt` erzeugt |
| Host-Lauf 2 | `.txt` vorhanden -> nichts eingereiht, Fakeskip nicht gestartet |
| Gefundener Fehler | erste Fassung startete comskip doppelt (Event-Handler und Timer scannten parallel) -> Handler reiht jetzt nur unter demselben Interlocked-Guard ein |

Nicht geprueft: echtes comskip.exe, SetupTV-UI, Dienst-Lauf im produktiven TV Server.

## Paket

`tools/build_template.py` (NS `a1d4c7e9-3f2b-4b6d-8c5e-9e0f1a2b3c4d`, Version 1.0.0.999, Ziel `%TvServerPlugins%\ComSkipMonitored.dll`), MpeIndex `installable=1`,
`tools/package.py` -> 1 Datei, 9.736 B, SHA-256 `9df184a0aad34ec12a664148351f9679aa88c0dc2be86ca83492d03a4a605b96`.
