# P4 plugin-window runtime matrix (pilot / running)
Generated from `audit/p4-windows/*.json`. Each case opens the plugin's first window id in the selected skin in the P4 full client and parses the client log.
| Arch | Skin | Plugin | Window | Opened | Missing controls (plugin XML) | Skin errors | Log errors |
|---|---|---|---|---|---:|---:|---:|
| x64 | aMPed | APODPlugin | 3355 | yes | 0 | 0 | 7 |
| x64 | aMPed | MovingPictures | 96742 | yes | 4 | 0 | 6 |
| x64 | Titan | APODPlugin | 3355 | yes | 0 | 0 | 4 |
| x64 | Titan | MovingPictures | 96742 | yes | 6 | 0 | 4 |

## Findings in the pilot
- **aMPed / MovingPictures**: missing controls in plugin skin XML: movingpictures.xml:2, movingpictures.xml:5, movingpictures.xml:7, movingpictures.xml:12
- **Titan / MovingPictures**: missing controls in plugin skin XML: movingpictures.xml:2, movingpictures.xml:20, movingpictures.xml:5, movingpictures.xml:7, movingpictures.xml:12, movingpictures.xml:13

## Running the full matrix
Each case starts the 115-package P4 full client (~20 s after warm-up). The runner is resumable and writes one JSON per skin/plugin:
```text
python C:\OpenCode\mp-tools\audit_p4_windows.py --arch x64 --skins all --plugins all --wait 70
python C:\OpenCode\mp-tools\summarize_p4_windows.py
```
