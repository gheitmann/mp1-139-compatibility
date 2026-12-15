# Intelligent Frame Correction 2.0.4.0 — Port-Worksheet (MediaPortal 1.39)

## Quelle

| | |
|---|---|
| Repo | `github.com/Marvman/intelligent-frame-correction`, HEAD `90c5936` ("Fixed compatibility with MediaPortal 1.6", 2015) |
| Version | 2.0.4.0 (AssemblyInfo); letzte MPE1 im Repo: 2.0.3 |
| Projekte | `IntelligentFrameCorrection` (Prozess-Plugin, Library), `IntelligentFrameCorrectionUI` (Setup-Fenster, Library), `IFCTests` |

## Buildhuerden und Fixes

1. `FrameAnalyzer.cs` hatte `using Microsoft.DirectX.Direct3D;` (ungenutzt, kein Direct3D-Typ in der Datei) -> Zeile entfernt. Danach `build_plugin.py ... x64 AnyCPU`: 0 Fehler (6 Warnungen), 297.472 B, AnyCPU.
2. UI-Projekt scheiterte per `ProjectReference` auf das IFC-Projekt (Temp-Kopie ungepatcht, v4.0-Referenzen fehlen -> MSB3644) -> `ProjectReference` ersetzt durch `Reference` mit HintPath `..\build\x64\IntelligentFrameCorrection.dll`; Build 0 Fehler, 59.392 B, AnyCPU.
3. x86-Build beider Projekte: 0 Fehler.

## Laufzeittests

| Lauf | Ergebnis |
|---|---|
| x64 | `IntelligentFrameCorrectionUI.dll file version: 2.0`, `Plugin: '...\IntelligentFrameCorrection.dll' / Version: 2.0.4.0`, `I.F.C.: Config loaded!`, `not found in Mediaportal.xml so adding it now`, keine Fehler |
| x86 | dito, `I.F.C.: Config loaded!` |
| x64 mit Paket | 18 Dateien geschrieben, `data\IntelligentFrameCorrection.xml` vorhanden, Plugin laedt aus dem Paket |

## Paket

Template aus `MpeRelease/IntelligentFrameCorrection_2.0.3.MPE1` (`tools/template_from_mpe1.py`):
Version 2.0.4.999, MP-Dependency 1.4.0.0-1.999 WarnOnly, `C:\Users\Marv\...`-Pfade auf Repo-Pfade umgeschrieben;
`tools/prune_missing.py` entfernt 4 Eintraege fuer nicht existierende `Default/DefaultWide settings.xml`.
MpeIndex `installable=9`, `package.py` -> 9 Dateien, 259.198 B, SHA-256
`0e9a381534ec7f47dcf9cbd8db9a56033ff89879fb3f0e0b1f9c1e0daff7e3c7`.
