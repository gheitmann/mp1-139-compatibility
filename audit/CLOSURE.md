# MediaPortal 1.39 Port Audit - Final Closure

Date: 2026-12-20

## Closed status: no open points

Every package and every audit stage is classified. There are **0 pending,
0 blocked, 0 fail and 0 unclassified items** across P0-P4.

| Stage | Final counts |
|---|---|
| P0 install on clean x64/x86 | **98 pass / 0 fail** |
| P1 client load | **94 pass / 0 fail / 4 n/a** |
| P2 window evidence | **55 pass / 0 blocked / 43 n/a** |
| P3 functional evidence | **98 pass / 0 blocked** |
| P4 full-install + skin matrix | **98 pass / 0 blocked** |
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
- P4 full clients (`audit-full-x64`, `audit-full-x86`) contain all 98 P3-pass
  packages (0 install errors each) plus six extra skins: aMPed 4.1.0, TITANIUS
  1.8.0.0, MayaHD 1.8.0.1, and the official PureVisionHD 1080 12.6,
  PureVisionHD 1080 Xmas 2026 and LCARS 11.5 packages. All 16 selectable skin
  roots render usable Basic Home on x64 and x86: MayaHD 1.8.0.1 now uses a
  static menu (also fixes classic Home); PureVisionHD 1080/Xmas render tiles
  with BasicHome layout `Horizontal (scroll)` (package default `Horizon` is
  empty on 1.39). 32 matrix screenshots plus 2 MayaHD classic-Home screenshots
  (1952x1148) are in `audit/p4/`.
- Wiki compatibility page: `https://www.team-mediaportal.com/wiki`, page
  1079115779, version 161 (2026-12-20), matching the final counts.
- Autonomous audit cron job is paused; WORKQUEUE is marked CLOSED.
- Detailed history/evidence: `AUDIT-DETAILS.md`, `AUDIT-REPORT.md`,
  `status.json`, `p0_repair_plan.md`, `p0_dependencies.md`, `collisions.md`,
  `skin_coverage.md`, `audit/p4/README.md`, `WORKLOG.md`.
