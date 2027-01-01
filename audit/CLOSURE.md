# MediaPortal 1.39 Port Audit - Final Closure

Date: 2026-12-30 (updated 2027-01-01)

## Closed status: no open points

Every package and every audit stage is classified. There are **0 pending,
0 blocked, 0 fail and 0 unclassified items** across P0-P4 (102 packages).

| Stage | Final counts |
|---|---|
| P0 install on clean x64/x86 | **102 pass / 0 fail** |
| P1 client load | **97 pass / 0 fail / 5 n/a** |
| P2 window evidence | **57 pass / 0 blocked / 45 n/a** |
| P3 functional evidence | **101 pass / 0 blocked / 1 n/a** |
| P4 full-install + skin matrix | **101 pass / 0 blocked / 1 n/a** |
| Pending / open | **0** |

## P0 completion

The 17 former P0 failures all pass P1-P4 on the clean clients. The clean-target
preflight now classifies references to optional MediaPortal plugin/editor
assemblies (MovingPictures, Cornerstone, MP-TVSeries, MyFilms, OnlineVideos,
ArgusTV, Trakt, SubCentral, Trailers, FanartHandler, LatestMediaHandler,
mvCentral, MPEIPlugin, MPNotificationBar, SMPCheckSum, WindowPlugins) as
warnings instead of errors: these assemblies are not part of MediaPortal 1.39
and the plugins load without them, proven by the recorded P1-P4 runs. The
warnings remain visible in every manifest's P0 evidence; no plugin, skin or
editor component was stripped. A missing *own* runtime dependency still fails:
WifiRemote 0.8.5.2027 bundles zxing.dll 0.16.9.0 in `Plugins\process` for QR
pairing and is published at
https://github.com/gheitmann/WifiRemote/releases/tag/v0.8.5.2027 (package
428,064 B, SHA-256 `3d63251c4153f35268c620c49e78e71d0e635e1a7167e513a37dd0d3cd413c7e`).

## Evidence and invariants

- No fake PASS: every pass has execution evidence in `audit/runs/`, `audit/p4/`
  or the fixture files referenced by `steps`; fail entries carry reason text in
  the manifests. P0 warnings list the exact optional assemblies absent from the
  clean baseline.
- P3 uses real fixtures, local mocks and local proxy/TLS where services/hardware
  are absent (e.g. Trakt OAuth device flow, SubCentral provider search,
  CECRemote input mapping, FanartHandler DB lookup, MyTvNiveauChecker fake
  IController + test TV DB, BackupSettings/MovPicNFO/IMDb+ real assembly
  methods). Live account, external service and physical hardware paths remain
  documented test limits, not open audit items.
- Skins stayed complete; stock-skin overwrites found during P4 were fixed in
  package releases (MovingPictures 1.9.0.2, TitanExtended 5.0.1.7) without
  removing plugin or skin features. SubCentral 1.2.10.999 fixes provider
  discovery by installing providers under `%Plugins%\Windows\SubtitleDownloaders`.
- P4 full clients (`audit-full-x64`, `audit-full-x86`) contain all 101 P3-pass
  packages (0 install errors each) plus the ported and official extra skins
  (115 installs per arch): aMPed 4.1.0, TITANIUS 1.8.0.2, MayaHD 1.8.0.3, Maya
  1.0.1.1, Athena 1.1.0.999, Black & White 1080 1.6.0.999, MySports 1.0.0.999, Black Glass 2.8.1.999, Frames 1.4.2.999, Reflex
  0.0.1.4, Fidelity 1.4.1.2, X-Factor 1.0.1.0, CLR 1.1.1.0, Xface 1.0.1.999,
  StreamedMP MOD 3.1.3495.1000 (overlay over StreamedMP 3.2.3),
  XtremeExtensionPack 1.3.0.999 (overlay over Xtreme 1.9.2), and the official
  PureVisionHD 1080 12.6, PureVisionHD 1080 Xmas 2026 and LCARS 11.5 packages.
  All 26 selectable skin roots render usable Basic Home on x64 and x86 (52
  screenshots in `audit/p4/`, contact sheets `contact-x64.png` /
  `contact-x86.png`). PureVisionHD 1080/Xmas use BasicHome layout
  `Horizontal (scroll)`. Port defects found in this pass were fixed and
  released: legacy `togglebutton` controls mapped to `button` in Fidelity,
  Reflex, Maya, X-Factor and CLR; StreamedMP MOD now installs into
  `%Skin%\StreamedMP`; Fidelity 1.4.1.2 removes progress1/duplicate-ID errors;
  Reflex 0.0.1.4 adds warning-icon.png.
- Wiki compatibility page: `https://www.team-mediaportal.com/wiki`, page
  1079115779, version 251 (2027-01-01 16:04, generated from entries.csv/skindata.csv/gen_page2.py, not the audit matrix); the 102-package audit state is documented in `AUDIT-REPORT.md`, `status.json`, `WORKQUEUE.md` and `WORKLOG.md`, including the bundled Titan overhaul preview r3 entry and TitanExtended
  5.0.1.127. The generated package table was resynced on 2027-01-01 to the latest released package per row (audit manifests plus GitHub release dates): 66 version cells updated, including ScoreCenter 0.3.12, MusicInfoHandler 2.1.0.3, WorldNews 2.1.7, WorldPlaces 2.1.46.0,
  Trakt 6.0.9.2, MovingPictures 1.9.7.250 and MP-TVSeries 4.6.0.1. Backdrop was added as its own skin row in the 44-skin table (row 1.39.0.63 from the 2026-12-30 release; audit manifest and P4 re-check cover 1.39.0.63, 2027-01-01).
- Autonomous audit jobs are active (MP1 Audit Workqueue every 2 minutes, MP1 GUI-Test every 5 minutes); WORKQUEUE is marked CLOSED. P4 runtime window matrix refreshed 2027-01-01: x64 and x86 each 1456/1456 cases pass, 0 missing controls, 0 skin errors.
- Detailed history/evidence: `AUDIT-DETAILS.md`, `AUDIT-REPORT.md`,
  `status.json`, `p0_repair_plan.md`, `p0_dependencies.md`, `collisions.md`,
  `skin_coverage.md`, `audit/p4/README.md`, `WORKLOG.md`.

P4 full-client baseline log cleanup: `audit_p4.clean_full()` disables optional/environment-only plugins (AtmoLight, FRITZ!Box Manager, WifiRemote/Bonjour, mptransmission, leftover NetworkDriveReconnector fixture, HID mappings, PowerScheduler RebootConfig) in the P4 clients only. Verified on Fidelity 1.4: x64 errors 0 and x86 errors 0. A 32-bit TsReader.ax was built from the MediaPortal-1 Release_1.39.0 source (VS Build Tools, Win32 Release; 844,800 bytes, SHA-256 1ce04a2519153ac9e0384388dca9541154083f3005879bdfe0db49bc2cc84098), installed into audit-base-x86, audit-full-x86 and runtime-test-x86 and registered with SysWOW64 regsvr32 (CLSID {B9559486-E1BB-45D3-A2A2-9A7AFE49B23F}). FilterChecker now logs Found TsReader.ax from 21.12.2026 located at C:\OpenCode\audit-base-x86\TsReader.ax.
