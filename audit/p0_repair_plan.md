# P0 repair backlog - CLOSED (0 open cases)

Status: all 98 packages pass P0 on clean x64/x86 baselines.

The 17 former P0 failures had only optional cross-plugin/editor assembly
references on the clean baseline and all passed P1-P4. `preflight_mpe1.py` now
reports declared optional plugin assemblies as warnings and keeps unresolved
own dependencies as errors. WifiRemote 0.8.5.2027 adds the missing own QR
dependency `zxing.dll` 0.16.9.0 (package 428,064 B, SHA-256
`3d63251c4153f35268c620c49e78e71d0e635e1a7167e513a37dd0d3cd413c7e`).

No skin, plugin or editor feature was stripped. The P0 manifest evidence keeps
the full optional-assembly warning list for auditability.
