# Uninstall probe (.mpe1 install -> MpeCore uninstall in a sandbox)

Tool: `mp-tools/uninstall_probe.py <package.mpe1>` (sandbox `C:\OpenCode\uninstall-probe`, never the
real MediaPortal installation).

1. `mpei_install.py` extracts the package payload into the sandbox (`base/Plugins`, `base/data/...`).
2. `mp-tools/mpeprobe/UninstallProbe2.exe` (C# x86 build against MpeCore from `aMPed/_incoming/mpe`,
   because that MpeCore is 32-bit) initialises `MpeInstaller`, overrides the MediaPortal path provider
   to the sandbox, builds an `UnInstallInfoCollection` from the package's `UniqueFileList`
   (`OriginalFile`, `CreationTimeUtc`, size, `InstallType` - the same record the Extension Manager
   saves) and calls `PackageClass.UnInstall()`.
3. The script compares snapshots before/install/after and reports leftover files, changed pre-existing
   files and new empty directories.

Results (15 December 2026):

| Package | Installed files | Uninstalled | Leftover files | Notes |
|---|---|---|---|---|
| MyFilms 6.1.2.999 | 14 | 14 | 0 | one empty `data/language/MyFilms` remains (directory record not part of the probe record) |
| WorldWeather 1.2.0.999 | 1 | 1 | 0 | |
| UpdateControl 1.9.1.999 | 1 | 1 | 0 | |
| TVWishList 1.4.6.999 | 11 (2 entries target `%TvServerPlugins%`, outside the client sandbox) | 11 | 0 | |
| MultiShortcut 2.7.0.0 | 4 | 4 | 0 | |

Note: packages that install only to `%TvServerPlugins%` (EPG Cleaner, ComSkip Monitored) are skipped by
the client sandbox mapping; they were verified directly in the real TV Server (see
`TVSERVER-REAL-VERIFICATION.md`). Pre-existing files were never modified or deleted by the uninstall.
