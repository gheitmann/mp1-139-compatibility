# P0 dependency findings

Generated from manifest evidence (audit/scratch/gen_p0_docs.py).

No unresolved P0 dependencies remain. All 98 packages pass clean-target
preflight; optional plugin/editor assembly references are recorded as P0
warnings in each manifest (runtime load without them is covered by P1-P4).
WifiRemote 0.8.5.2027 bundles its own `zxing.dll` 0.16.9.0 dependency.

Total P0 failures: 0
