# Real TV Server verification (MediaPortal 1.39 x64, 15 December 2026)

Permission was given to change/delete/reinstall the local TV Server installation for testing.
Backup before the test: `mp-tools/tvsp/prod-backup-20261215/` (Plugins_backup = original 9 files,
Gentle.config.bak, MpTvDb_before.sql 770,947 B). Production DB at start: 72 recordings (0 active),
0 schedules, 20 channels, 96 setting rows, all plugin flags false.

## What was tested in TVService x64 v1.39.0.0

The produced plugin DLLs were copied into `%TvServerPlugins%` (Program Files TV Server\Plugins) and the
plugins were enabled in the Setting table (`plugin<Name>=true`), then the service was restarted.

| Plugin | Loaded | Started | Stop behaviour |
|---|---|---|---|
| EPG Cleaner & Schedule Repair 1.0.3.999 | yes | yes (event hook registered) | clean (`EpgCleaner stopped`) |
| ComSkip Monitored 1.0.2.999 | yes | yes (`baseline: 72 existing recording(s) remembered`) | clean (`ComSkipMonitored stopped`) |
| TsBufferExtractor 0.6.2.0 | yes | yes (port 9998 open) | clean |
| TV Movie EPG import++ 1.7.0.84 | yes | yes (`started all`; `enrichEPG 1.6.4.1`) | clean |
| SchedulesDirect EPG Client 1.11.0.2 | yes | yes (creates its setting rows; no credentials configured -> "Unable to download program guide") | clean |
| TVServerKodi 1.25.0.143 | yes | yes (`Start listening on port 9596`, port open) | clean |
| TvWishList 1.4.6.999 | yes | yes | clean after fix (see below) |

All seven enabled together: service start 10:17:33, all plugins `started`, UDP/TCP listeners 31456,
9998, 9596 open, `TV Service is being stopped` 10:17:58.141 -> `TV Service: stopped` 10:17:58.747
(0.6 s, state STOPPED).

## Bugs found and fixed

1. **EPG Cleaner / ComSkip Monitored (clean-room builds) were rejected at load**:
   `PluginManager: ... is incompatible with the current tvserver version and won't be loaded!`
   Cause: the TV Server `CompatibilityManager` needs the assembly attribute
   `[assembly: CompatibleVersion("1.39.0.0", "1.1.8.0")]` (without it the designed-for version defaults
   to 1.0.0.0, lower than the TVE subsystem 1.1.6.27644). Fixed in EPG Cleaner 1.0.3.999 and
   ComSkip Monitored 1.0.1.999 (reference to Common.Utils.dll, `Private=False`).
2. **ComSkip Monitored queued all 72 existing recordings and logged the missing comskip.exe every
   second** (1.0.1.999). Fixed in 1.0.2.999: baseline of existing recordings on start
   (`ComSkipMonitored_SkipExisting`, default true) and missing-exe message throttled to 10 minutes.
   Evidence: `baseline: 72 existing recording(s) remembered (not queued)`, queue file stays empty.
3. **TvWishList 1.4.5.0 blocked every TVService shutdown**: `TvWishListTV30.Stop()` called
   `NamedPipeClientStream.Connect()` on its dummy pipe without timeout; with no pipe server listening
   the service stayed in STOP_PENDING (>2 minutes, had to be killed). Fixed in 1.4.6.999 with
   `Connect(500)`. The server DLL was additionally rebuilt AnyCPU (project default PlatformTarget x86
   caused `BadImageFormatException` in the x64 TVService). Evidence: stop 10:17:58.141 -> stopped
   10:17:58.747, `TvWishList stopped`.

## Restore

After the test: service stopped, the 10 added DLLs removed, original 9 plugin files copied back,
MpTvDb restored from the dump (sql restore rc 0; 89 setting rows, 0 plugin flags true, 4200 program
rows), `comskip/queue.txt` emptied. TVService started again with only the original built-ins and shows
`TV Service: Started`. Backups remain in `mp-tools/tvsp/prod-backup-20261215/`.

## List update (15 December 2026, later)

After the real-service run the four entries that were still in section 3 ("builds against 1.39, runtime
test still open") were moved to "plugins running on 1.39": TVServerKodi, Schedules Direct, TV-Movie EPG
Import++ and TsBufferExtractor. Summary: 56 plugins running, 1 building/test open (Subtitle Downloader,
which so far only compiles after NuGet restore and has no runtime test or package yet). Wiki version 61.
