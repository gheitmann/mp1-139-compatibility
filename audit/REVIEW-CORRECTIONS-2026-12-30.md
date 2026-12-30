# Static review corrections, 2026-12-30

A second static review of the MediaPortal 1.39 plugin and skin ports covered the changed C#/VB code, MPE1 manifests and skin XML across the maintained repositories. Findings were grouped into P0, Medium, Low and P2 waves; each wave was rebuilt, pushed and exercised in the isolated x64 client before closure.

| Wave | Scope | Result |
|---|---|---|
| P0 | Broken skin XML, invalid `SetBlank("#...")`, window/dialog control visibility, `WorldNews` nested `listcontrol`, `WorldPlaces` hide/show pairing, legacy `LegacyBasicHomePlugin` | fixed, rebuilt, x64 client verified |
| Medium | `<Sections>` installer templates in 73 repos, branch naming, `<import>` targets, recursive facade control discovery (`WorldNews 2.1.7.0`, commit `56c145d`) | fixed, rebuilt, x64 client verified |
| Low | 35 low findings across 33 repos (config keys, numeric tags, `valign`, localized strings, package sidecars) | 35/35 fixed, rebuilt, x64 client verified |
| P2 | Skin font/texture translation (~8,600 font, ~7,400 texture, ~1,270 attribute replacements), 11,565 decorative duplicate IDs, 45 dead includes, 2,653 interactive ID collisions, 118 orphan `defaultcontrol` targets | 31+ repos updated, `invalid_font`/`xml_parse_error`/`invalid_align`/`invalid_numeric_tag`/`missing_defaultcontrol` = 0 in the final skin scans |

Final P2 skin scan: scope A `13,316 -> 2,984` (-77.6%), scope B `11,540 -> 4,792` (-58.5%). Final x64 client run on migrated `MayaHD`: 58 s to window, 1,429 log lines, clean `WM_CLOSE`, only the 4 known baseline `[ERROR]` lines and no skin-related errors.

Rebuilt `.mpe1` packages and `.sha256` sidecars were synced to the corresponding GitHub releases (17 updated assets, plus new `MayaHD v1.8.2.3`, `Reflex v0.0.3.3`, `WorldPlaces v2.1.46.0`). `WatchedSynchronizer_0.5.4.5.mpe1` passed `preflight_mpe1.py`; `Trakt` MSBuild x86/x64 completed with 0 errors.

Remaining scan categories are not defects: intentional `facadeview` + layout ID pairs (`720`/`107`), shared `textboxscrollup` scroll-panel IDs, dynamic `#`/`%` texture expressions, MP `-` sentinels, and 465 skin-ownership/payload declarations. Hardware- and live-service paths (CEC adapters, AtmoLight LEDs, caller-ID hardware, Vera/FRITZ!Box, Kodi/MariaDB sync) remain open for community testing.
