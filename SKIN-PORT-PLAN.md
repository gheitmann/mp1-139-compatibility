# Skin porting to MediaPortal 1.39 — preparation and playbook

Status: 14 December 2026. Written after the aMPed 4.1.0 mistake: the port was
built from the repository package only, and the 1080p layout conversion that had
been sitting in the skin's forum category since 2015 was found weeks later. This
document exists so that the next skin starts with evidence, not with assumptions.

**Rule zero: no skin gets touched before phase 1 is complete.**

---

## 1. Phase model

| Phase | Goal | Tooling | Time per skin |
|---|---|---|---|
| **0. Triage** | decide whether the skin is worth it at all | repository entry, forum RSS, this document | 15 min |
| **1. Intake** | know exactly what the package contains | `mpe_extract.py`, `audit_skin.py` | 30–60 min |
| **2. Baseline** | know how it behaves on 1.39 unmodified | portable x86/x64 client, `MediaPortal.log` | 30 min |
| **3. Layout** | correct coordinate space (720 → 1080) | `MP Skin Converter` + `TagList.xml`, `scale_skin.py` | 0.5–4 h |
| **4. 1.39 fixes** | windows, IDs, fonts, imports | `audit_skin.py`, reference skins | 2 h – 2 days |
| **5. Media** | texture limit, palette, sharpness | `upscale_assets.py`, `optimize_png.py` | 0.5–1 day |
| **6. Package + release** | installable MPEI, verified | `build_template.py`, `package.py`, MpeCore | 1–2 h |

The phases are gates: phase 3 does not start until phase 1 and 2 produced numbers,
and phase 6 does not start until phase 5 left no unresolved texture, no unknown
font and no parse error behind.

---

## 2. Phase 0 — triage

1. Read the repository entry: version, last update, author, support thread.
2. Read the **forum category RSS** of the skin (`/forums/<slug>.<id>/index.rss`).
   A skin with a 2014 repository entry can still be alive; two of the five ports
   so far were.
3. Search the category for a *layout variant* or *HD version* of the same skin.
   aMPed had one (2015, 439 XML); it was worth more than a month of work.
4. Stop here if: no source package (skin without package), the skin is an add-on
   of a skin we do not port, or the author still maintains it (talk to them
   instead of forking).

## 3. Phase 1 — intake

```
python mpe_extract.py <package.zip> <work>/ex       # puts files at their real destinations
python tools/audit_skin.py <work>/ex/<Skin>         # static audit -> report/audit_<skin>.json
```

Measurements that matter (all from the audit):

| Metric | Why it matters |
|---|---|
| `xml_files` | size of the layout work |
| `images`, `palette_pngs` | palette PNGs cannot carry alpha upscaling cleanly; they need a conversion pass first |
| `images_over_1920` | must be 0, MediaPortal's texture limit |
| `unresolved_textures` | missing artwork, or an add-on that needs its parent skin present |
| `unknown_fonts` | references to fonts no `fonts.xml` defines |
| `missing_imports` | broken `<import>` targets |
| `parse_errors` | XML that no longer parses |
| `distinct_window_ids` | how much of the skin is plugin surface (Xtreme: 1,037) |

Add-on skins (Titan Extended, themes) must be audited **on top of** their parent
skin, otherwise the unresolved-texture count is meaningless (Titan Extended: 128
"missing" textures that simply live in Titan).

## 4. Phase 2 — baseline in the client

Install the untouched package into a portable client, select it, start, screenshot.
The log tells you what the skin itself does wrong (`SKIN: Missing ...`,
`GUIWindow:OnWindowLoaded ... missing control id`, type errors) before you change
a single file. Keep the log; it is the before/after proof later.

## 5. Phase 3 — coordinate space (the part that is already solved)

MediaPortal skins authored before ~2016 use a 1280x720 coordinate space and are
scaled up by the engine. On a 1080p screen that costs sharpness. The community
solved this in 2015 with the **MP Skin Converter** by *Bavarian* and a complete
tag list by *catavolt* (`MP Skin Converter/TagList.xml`, 108 tags: 59 x-position,
61 y-position, 13 pass-through).

Do not invent a tag list. Our own first attempt covered 16 tags; the community
list covers 108, including keyboard, PIN dialog and scrollbar offsets that would
otherwise stay at 720 values.

Procedure:

1. Scale with the full tag list, **truncating** (`int(v * 1.5)`), not rounding -
   the reference conversion does exactly that (aMPed: 11,193 values compared,
   0 deviations afterwards).
2. Take the manual corrections of a known conversion value by value
   (`patch_from_hd.py`); authors adjust base widths in `references.xml`, font
   heights and a handful of plugin setting pages by hand.
3. Leave media untouched in this phase.

Skins that are *already* 1080 (Xtreme 1.9, LCARS 11.5, PureVisionHD 12.6,
Titan Extended 5.0.1.5) skip phase 3 entirely - check before scaling, otherwise
the layout is blown up twice.

## 6. Phase 4 — the 1.39 fixes

Known, repeatable deltas between a 2013-era skin and 1.39:

| Delta | Fix |
|---|---|
| new core windows | add `DialogUserRating`, `PictureExifInfo`, `myNotifier`, `VolumeOverlay`, `settings_Extras` (copy from Titan 1.39, remap to the skin's assets) |
| changed window IDs | topbar 3004 → 3005, `DialogPreview` 2012 → 4587, four Trakt IDs |
| fonts | undefined names (`font9`, `dingbats`, …) → alias to `font12`/`font18` in every `fonts.xml` |
| imports | drop references to files that no longer exist, add `common.default.background` where the skin relied on an older include |
| `SkinSettings.xml` | package as `NeverOverwrite`, expressions checked against MP1-5257 |
| plugin windows | keep, but do not repair third-party plugin skins - they are the plugin author's job |

Work order inside the phase: window-ID report first (mechanical), then fonts, then
imports, then the added windows (the only part that needs design decisions).

## 7. Phase 5 — media

1. **Palette PNGs → RGBA** before any upscale (LCARS 564, Xtreme 849). A palette
   image with a transparency index loses its edge quality when resampled.
2. **Never above 1920 px.** aMPed had 95 images at 2880/4320/6480 px from repeated
   upscale runs; MediaPortal renders them as mosaic. `optimize_png.py` caps them.
3. Upscale only what is visible at 1:1: icons and overlays with Lanczos plus
   unsharp mask, hero backdrops with Real-ESRGAN, everything else stays original.
4. Record every change in a manifest (`report/asset-upscale.json`), otherwise the
   next pass cannot tell what was already processed.

## 8. Phase 6 — package and release

- MPEI with `<Sections>` (Welcome/Install/Finish), `Force to uninstall on update = no`,
  `UniqueFileList` regenerated by MpeCore, `PlatformCompatibility = AnyCPU`.
- Headless install/uninstall check against a sandbox before publishing.
- Runtime proof in **both** clients, screenshot, log line `Main: Skin is <name>`.
- Release with package plus `.sha256`, English release notes, credits for the
  original author and for any layout conversion used.

---

## 9. Measured candidates

All figures from the repository package, extracted and audited on 14 December 2026.

| Skin | Version (date) | XML | Images | Palette PNGs | Unresolved textures | Unknown fonts | Missing imports | Parse errors | 1080 already? | Effort |
|---|---|---|---|---|---|---|---|---|---|---|
| **Titan Extended** | 5.0.1.5 (2024-03) | 59 | 145 | 4 | 128 (needs Titan) | 24 | 12 | 0 | yes | **S** - done 5.0.1.6 |
| **LCARS** | 11.5 (2023-11) | 508 | 6,285 | 564 | 105 | 12 | 3 | 1 | yes | **S** - done 11.5.1 |
| **Xtreme** | 1.9 (2025-07) | 1,478 | 3,219 | 849 | 43 | 6 | 2 | 0 | yes | **S** - done 1.9.1 |
| Avalon | 1.5.2.0 (2015-01) | 500 | 1,537 | – | – | – | – | – | no | M 2–3 d |
| Avallanche | 1.6.0.9 (2014-11) | 582 | 1,534 | – | – | – | – | – | no | M 2–3 d |
| Mustayaluca | 0.6.2.0 (2014-01) | 400 | 1,784 | – | – | – | – | – | no | M 2–3 d |
| StreamedMP | 3.2.1.0 (2017-11) | – | – | – | – | – | – | – | no | M, **read the x64 thread first** |
| PureVisionHD 1080 | 12.6 (2026-11) | – | – | – | – | – | – | – | yes | talk to catavolt, do not fork |
| Black Glass / Nova / HD | 2011–2012 | – | – | – | – | – | – | – | no | M each, four entries |
| Maya Skin, 4:3 variants, Xmas add-ons, logo packs | 2010–2015 | – | – | – | – | – | – | – | no | low value, skip |

"Avalon / Avallanche / Mustayaluca" are listed with the file counts from their
packages but were not audited in detail yet - that is phase 1 work, one hour each.

## 10. Recommended order

1. **Titan Extended** - smallest case, 59 XML, and it is an add-on: it proves the
   add-on handling (parent skin present, no duplicate media).
2. **LCARS** - modern (2023), 508 XML, one parse error to fix, large media set
   with 564 palette PNGs: exercises the whole media pipeline.
3. **Xtreme** - biggest XML estate (1,478), current (2025), 849 palette PNGs.
   Do it only after LCARS, and expect a week with plugin windows included.
4. **StreamedMP** - read the x64 support thread first; if the thread already
   contains a working x64 fix, take it instead of reproducing it.
5. The rest by demand, in the order of the forum activity column in the list.

## 11. Decisions (14 December 2026, by the user)

- **Plugin windows inside skins: yes, keep them.** A skin's plugin surface stays
  part of the port, even where the plugin itself is blocked; the window files are
  cheap to carry and the skin looks complete if the plugin ever returns.
- **720p variants: keep.** Every port therefore ships (or keeps in the
  repository) both the 720p tree and the 1080p tree - `tree-720/` and `tree/`
  in aMPed. The test matrix doubles; that cost is accepted.
- **PureVisionHD 1080: patch or pull request, never a fork.** catavolt maintains
  12.6 himself.

### Resulting first case: Titan Extended (phase 1 complete)

Measured as the delta against the bundled Titan 1.39 skin:

| Metric | Titan 1.39 | Titan + Titan Extended | Delta |
|---|---|---|---|
| XML files | 528 | 585 | **+57** |
| Images | 1,331 | 1,451 | **+120** |
| Palette PNGs | 216 | 219 | +3 |
| Window IDs | 546 | 747 | +201 (plugin windows - kept by decision) |
| Images over 1920 px | 0 | 0 | 0 |
| Parse errors | 0 | 0 | 0 |
| Unresolved textures | 118 | 120 | +2 real (+15 plugin-provided names) |

Work list, complete:

1. **Fonts (5):** `font8`, `font9`, `font16`, `font24` and `mediastream10tc` are
   referenced (`PandoraMusicBox.xml`, `MyFilms*`, `PowerControl.xml`, themes) but
   not defined in Titan's `fonts.xml` - alias to the nearest defined size in the
   add-on's own `fonts.xml`. `#label.font` is a skin property, not a font - no action.
2. **Imports (2):** `BasicHomeEditor.xml` and `BasicHomeEditorDefines.xml` are
   imported by `Themes\DWHD Home\settings_GUI_Skin.xml` and
   `Themes\DWHD Home\BasicHome.xml` but exist neither in Titan 1.39 nor in the
   add-on. Either drop the two `<import>` lines or ship the editor files - the
   theme only needs them for its skin-settings page.
3. **Textures:** the 15 new unresolved names are plugin-provided
   (`MyFilms*`, `Pandora`, `PowerControl`) - no artwork to add.
4. **Themes:** three theme versions to align with `references.xml` (1.4.0.0),
   otherwise MediaPortal silently falls back to "Skin default".

Effort stays **S** (0.5-1 day including both client runs), and it establishes the
add-on workflow: intake on top of the parent skin, delta report, font/import
fixes, package, two runtime proofs.
