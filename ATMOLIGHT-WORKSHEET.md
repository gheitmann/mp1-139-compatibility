# AtmoLight 1.18.6.999 – Port Worksheet (MediaPortal 1.39, SharpDX)

## What was blocking 64-bit

The MP1 plugin (upstream 1.18.6.0, last source change 2016) mixed three DirectX layers:

- Managed DirectX (`Microsoft.DirectX.Direct3D.Surface`, `SurfaceLoader.SaveToStream`) in
  `Plugin.cs` for copying the FrameGrabber surface into an RGB render target and converting it to BMP.
- SlimDX 4.0.13.43 (x86) in `DXCapture.cs` (class `DxScreenCapture`, no callers) and an unused
  `using SlimDX;`.
- A native x86 C++ DLL `AtmoDXUtil.dll` (`VideoSurfaceToRGBSurfaceExt`) doing
  `IDirect3DDevice9::StretchRect` on the source/destination surfaces, P/Invoked from `Plugin.cs`.
  This was the actual 32-bit blocker.

## Port result

| Item | Result |
|---|---|
| Projects | `AtmoLight.Core` and `AtmoLight.MediaPortal1`: TargetFramework v4.0 → v4.7.2, platform x86 → AnyCPU (output `bin\Release`), project references to MP 1.39.0.0 (`Core`, `Common.Utils`, `Utils`, `Dialogs`) |
| Framework removal | removed `SlimDX` and `Microsoft.DirectX*` references; added `SharpDX`, `SharpDX.Direct3D9`, `SharpDX.Mathematics` 4.2.0.0 (HintPath from the MP 1.39 program folder, `Private=False`) |
| Capture code | `Plugin.cs`: `rgbSurface` is now `SharpDX.Direct3D9.Surface`; render target via `Surface.CreateRenderTarget(GUIGraphicsContext.DX9Device, w, h, Format.A8R8G8B8, MultisampleType.None, 0, true)`; source surface wrapper `new Surface(pSurface)` (IntPtr from `FrameGrabber.NewFrameHandler` 1.39); resize via `sourceSurface.Device.StretchRectangle(source, RawRectangle(0,0,sourceWidth,height), rgbSurface, RawRectangle(0,0,captureWidth,captureHeight), TextureFilter.None)`; BMP stream via `Surface.ToStream(rgbSurface, ImageFileFormat.Bmp)` passed to `Core.CalculateBitmap(Stream)` — same approach as the upstream MP2 SharpDX code (`AtmoLight.MediaPortal2/Plugin.cs`) |
| Native helper | `AtmoDXUtil.dll` P/Invoke and payload removed; unused `DXCapture.cs` removed |
| Refresh rate | `GetRefreshRate()` uses `GUIGraphicsContext.Direct3D.Adapters[GUIGraphicsContext.DX9Device.Capabilities.AdapterOrdinal].CurrentDisplayMode.RefreshRate` (fallback `currentMonitorIdx`) instead of `Manager.Adapters` |
| Versions | `CompatibleVersion("1.39.0.0", "1.1.6.27652")`; MediaPortal1 assembly 1.18.6.999 (230.912 B), Core assembly 3.0.1.0 (128.000 B, explicit instead of `3.0.*`); both ILONLY/AnyCPU |
| Build | VS BuildTools 18 MSBuild, `Configuration=Release`, `Platform=AnyCPU`, `TargetFrameworkRootPath` = net472 reference assemblies. `AtmoLight.Core` needs NuGet package `Google.ProtocolBuffers 2.4.1.521` (downloaded to `Packages/`); `tools/build.py` builds both projects |

## Runtime test (MediaPortal 1.39, .NET 4.7.2)

| Client | Log evidence |
|---|---|
| x64 | `Plugin: '…\Plugins\process\AtmoLight.Core.dll' / Version: 3.0.1.0`; `Plugin: '…\Plugins\process\AtmoLight.MediaPortal1.dll' / Version: 1.18.6.999`; `Begin starting 'AtmoLight.Plugin'`; `AtmoLight: Version 1.18.6.999`; `Core Version 3.0.1.0`; `AtmoWinHandler - AtmoWin as target added`; `Changing AtmoLight effect to: LEDsDisabled`; `API - multicast receiver has started` |
| x86 | identical: Core 3.0.1.0, plugin 1.18.6.999, start sequence, API multicast receiver started |

Only error in the clean test clients: `AtmoWinHandler - AtmoWinA.exe not found!` (the default
target software is not installed; expected). Frame capture itself (`OnNewFrame` with a live video
surface, `StretchRectangle`/`ToStream`) was not exercised in the test run because it needs video
playback, the MediaPortalLiveMode effect and a configured LED target/handler. The code path mirrors
the upstream MP2 SharpDX implementation and MP1's own `FrameGrabber`/`PlaneScene` usage.

## Package

`dist/AtmoLight-1.18.6.999-MP139.mpe1` — 10 payload files, 418.104 B, SHA-256
`5d7ec93f50d266184274030e0b251ccf3b64d43f044a8d9bbad214c90ef4756c` (same extension id
`8d2c6d9d-03c8-4144-b0b8-85e3a2b0e001` as upstream).

Main group: `AtmoLight.MediaPortal1.dll` and `AtmoLight.Core.dll` + `Google.ProtocolBuffers.dll`
under `%Plugins%\process`, `USBDeview.exe`/`USBDeview-x86.exe` under `%Base%`.
Language files `nl/en/fr/de.xml` under `%Language%\AtmoLight\`; optional `ExtensionsPlugin` group
(extension_settings.xml, default off).
Sandbox install/uninstall probe: 0 leftover files, 0 changed pre-existing files, `RESULT: OK`.

## Remaining notes

- Third-party targets (AmbiBox/AtmoWin/Hyperion/AtmoOrb) need their external software/hardware; not
  part of this test.
- `USBDeview.exe`/`USBDeview-x86.exe` are unchanged upstream helper executables for the USB
  detection features and are not loaded into the MediaPortal process.
