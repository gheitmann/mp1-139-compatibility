# 1.39 port audit framework

## Why this exists

The compatibility list uses **✅ 1.39** as a release indicator: a package exists,
preflight passed and the client smoke test loaded its DLLs. It is **not** a proof
that every feature works. This directory records reproducible evidence in five
stages instead of one binary check.

| Stage | Meaning | Evidence |
|---|---|---|
| P0 | Package installable | Preflight against a clean 1.39 baseline |
| P1 | Loads/starts | Clean isolated client log: DLL loaded, process plugin started, no package error |
| P2 | UI renders | Main window opened by window id, screenshot archived |
| P3 | Core function | Fixture/assertions in the manifest (log, files, DB, mock) |
| P4 | Integration/skins | Full installed client and skin matrix without collisions |

`pending` means "not audited yet", not "working". `n/a` means the stage does not
apply (e.g. a process plugin has no GUI window). Hardware/external services are
listed separately in each manifest and must never be marked pass without evidence.

## Clean baselines

`C:\OpenCode\audit-base-x64` and `C:\OpenCode\audit-base-x86` are pristine
MediaPortal 1.39 clients assembled from the unpacked 1.39 installers with
`assemble_client.py`. They contain no ported plugins, a minimal valid
`MediaPortal.xml` and a `MediaPortalDirs.xml` pointing to themselves. The runner
copies a baseline into `audit-runs/` per test, so the baseline is never mutated.

The special 11 KB padding / `MediaPortal.xml` size rule: MediaPortal rejects
configuration files smaller than 10,000 bytes and starts Configuration instead;
the runner pads newly written audit configs accordingly.

## Commands

```text
python C:\OpenCode\mp-tools\audit_collisions.py
python C:\OpenCode\mp-tools\gen_audit_manifests.py
python C:\OpenCode\mp-tools\audit_runner.py --manifest audit/manifests/<id>.json --arch x64
python C:\OpenCode\mp-tools\audit_runner.py --manifest audit/manifests/<id>.json --arch x86
python C:\OpenCode\mp-tools\audit_report.py
python C:\OpenCode\mp-tools\audit_skins.py
```

Results are written to `audit/runs/<id>-<arch>.json`, `audit/manifests/<id>.json`,
`audit/status.json`, `audit/AUDIT-REPORT.md`, `audit/collisions.md` and
`audit/skin_coverage.md`.

## Findings (17 Dec 2026)

- 97 packages in the audit inventory (96 installed releases plus DVDArt 1.0.5.999).
- Collision scan: 76 destinations written by more than one package, **24
  cross-package content conflicts**, 46 identical duplicates.
- P0: **71 pass / 26 fail** on clean x64+x86 baseline. Failure categories:
  16 missing plugin dependency (provider mapped in `p0_dependencies.md`),
  6 external/unresolved dependency, 4 TV-Server-only payloads. With all port
  packages installed, 8 of the 26 install cleanly (conditional P0); 18 still fail
  because of unresolved/optional or version-specific dependencies.
- P1: for all 71 P0-pass packages completed: **67 pass on x64 and x86**, 4 `n/a`
  (MovPicNFO standalone EXE; StreamedMP/SubtitleDownloader/TitanExtended
  skin/resource packages). The 26 P0-fail packages are blocked at P0, not P1.
- P2: 23 `n/a` (process/no-GUI packages), 74 `pending` — window IDs/screenshots
  not yet defined in manifests.
- P3/P4: 97 `pending` — functional fixtures, external mocks and the integration/
  skin matrix are the next real work packages. Hardware/external services stay
  explicitly marked instead of being counted as passed.

## Status meanings

- `pass`: the stage was executed and verified on x64 and x86 (for P2: log token + full screenshot).
- `n/a`: stage not applicable (process plugin, overlays, standalone tool, skin/resource package).
- `blocked`: stage cannot be executed in the current clean test environment; reason is recorded in the manifest (`evidence`), never counted as pass.
- P3/P4 are `blocked` for all packages until functional fixtures and the skin/integration matrix are authored and run; P0-fail packages block P1-P4.

## Known baseline-only errors

The clean 1.39 baseline itself logs two harmless messages that the runner ignores:
`TexturePacker: Cleanup ... cache\Titan` (first start, cache missing) and
`Error initializing window:MediaPortal.GUI.RSS.GUIRSSFeed` (empty RSS feed list).
Native DLLs in `Plugins\process` such as `SQLite.Interop.dll` are scanned by
PluginManager with an informational `BadImageFormatException`; the runner and
smoke gate ignore that native scan for the matching file.
