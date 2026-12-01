# Changelog

## 0.12.0 — 2026-12-01

Removes AI generation, for the Claude directory's policy ("One tool returns an AI-generated media file") on 0.11.4.

- `.mcp.json` now connects to 3DJ's CAD endpoint, `https://www.3dj.app/api/mcp/cad`, which offers every CAD, print and configurator tool but none of the generation tools (`generate_from_text`, `generate_from_image_url`, `get_generation_status`, `list_providers`, `get_model_download_url`, `list_my_models`), and not `compose_design_brief`, whose render brief is a handoff to an AI image tool.
- Removed the `3dj-concept` skill. Organic and sculptural forms are modelled in B-Rep with lofts, sweeps and revolves through `3dj-make`.
- Tool reference, README, CONTRIBUTING, the other skills and the trigger evals no longer mention text-to-3D or image-to-3D. Text-to-3D stays available in the 3DJ web app; it is not part of this plugin.

## 0.11.4 — 2026-11-27

- `plugin.json`: restored `displayName: "3DJ Studio"`. It is a documented manifest field ("Name shown in UI in place of `name`", [manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference#displayname)), so 0.11.2 shouldn't have removed it. Without it, Claude shows the plugin as `3dj-studio`. The fourth unrecognized field the directory reported on 0.11.0 was `privacyPolicyUrl`, which the finding itself names as a listing field to keep.

## 0.11.3 — 2026-11-27

Keeps the plugin to its own connector, for the Claude directory's policy review.

- Skills and the tool reference no longer describe a third route to 3DJ through another connector's gateway tools. 3DJ is reached through this plugin's `3dj` server or the Claude app's 3dj connector, which matches the README's promise of no other network destinations.
- `3dj-design` no longer tells Claude to follow another plugin's skills, and the README no longer points to another marketplace to install from.
- CONTRIBUTING: a rule for both. Behaviour is otherwise unchanged.

## 0.11.2 — 2026-11-21

Clears the last unrecognized-field finding from the Claude directory review.

- `plugin.json`: removed `displayName`, which isn't in the manifest reference and was the fourth unrecognized field the directory reported on 0.11.0. The listing uses `name`; the README title still reads "3DJ Studio". Behaviour is unchanged.

## 0.11.1 — 2026-11-21

Fixes the Claude directory's findings on 0.11.0.

- `plugin.json`: removed `documentationUrl`, `supportUrl` and `termsOfServiceUrl`, which Claude Code doesn't recognise. `homepage` remains the documentation link, and the README links support and terms. `privacyPolicyUrl` and `icon` stay because the directory reads them for the listing.
- README: the install command is replaced by where to add the plugin in Claude, with setup steps for Claude Code and Cowork at 3dj.app/plugins.
- `3dj-configurator`: the embeddable page is described from the `cdnImports` values that `cad_get_configurator` returns, instead of a copied HTML block with hard-coded script addresses. The npm command is replaced by a web lookup of the runtime package. Behaviour is unchanged.

## 0.11.0 — 2026-11-08

- Removed the local bench (`skills/3dj-make/scripts/bench.mjs`) and `assets/icon.svg`. The Claude directory accepts scripts and files outside its allowed types only from Verified organizations, so the plugin now ships only Markdown, JSON, YAML and the PNG icon, and runs nothing on the person's machine.
- Every build, measurement and picture now comes from 3DJ's own tools: `cad_validate_script` (`preview: true`), `cad_render_views` with thin-wall and overhang highlights and section cuts, `cad_check_assembly`, `cad_compare_revisions`, `cad_import_model` for existing files, and `openscad_compile_model` for OpenSCAD source.
- `3dj-make` now defaults to 3DJ B-Rep, which renders pictures at every step without an account; OpenSCAD stays available when asked for.
- `3dj-design` compares directions with matching `cad_render_views` renders and measured sizes; `3dj-print` checks and orients with the overhang and thin-wall views; the `3dj-critic` agent reviews 3DJ renders and measurements.
- README disclosure updated: nothing runs locally and nothing is downloaded by the plugin.
- Fixed a stray control character in this changelog.

## 0.10.1 — 2026-11-06

- Skills use 3DJ's new tools in the work itself, not only in the reference:
  - B-Rep builds are checked by eye (`preview: true`, `cad_render_views`) and assemblies with `cad_check_assembly`; `cad_compare_revisions` shows changes.
  - Handoffs offer `cad_export_drawing` and review comments; print-readiness can measure STEP files via `cad_import_model`.
- Gear example moved to an 18/36 pair with a `cad_check_assembly` check. It explains that servers before 3DJ's 6 November gear-profile fix report interference on every `lib.gearPair`.
- Tool reference: `cad_import_model` documents `deleteModelId` (permanent; only on request); `cad_check_assembly` arguments; the full list of throttled public build tools.
- Text repairs: corrupted characters in the tool reference and changelog. The marketplace entry version now matches `plugin.json`, so strict directory validation is clean.

## 0.10.0 — 2026-11-06

- Synced with 3DJ MCP server 1.5.0 (32 tools, 9 public): added `cad_render_views` (inline orthographic/isometric/section/thin-wall/overhang PNGs), `cad_validate_script` `parameters` and `preview: true`, `cad_check_assembly` (interference & joint range sweep), `cad_compare_revisions` (visual diff overlay PNG + revision history), `cad_import_model` (`importedModel(id)` STEP/STL/GLB reference geometry), `cad_export_drawing` (A4 PDF/SVG/DXF manufacturing drawings with ISO 7200 title block), `cad_save_feature` / `cad_list_features` (`defineFeature` / `lib.mine`), and `cad_add_review_comment` / `cad_list_review_comments`.
- Updated `ui://3dj/configurator` MCP App (`v1.5.0`) with topological B-Rep edge rendering, starter selector, direct STL/STEP/GLB downloads, workbench deep link, translucent reference walls, and resilient `tool-input` / `tool-result` state retention.
- Added `authServerMetadataUrl` to `.mcp.json` and aligned version with `.claude-plugin/marketplace.json`.

## 0.4.1 — 2026-11-03

- Free build limits follow 3DJ's per-conversation throttle (it no longer counts every Claude user against one shared address); `rate_limited` handling spelled out.

## 0.4.0 — 2026-11-02

- New `3dj-configurator` skill: turns a parametric model into a live three.js configurator whose sliders rebuild the real CAD solid. It writes configurator-friendly parameters (customer-facing knobs, safe derived values, joints as knobs) and validates the extremes. It shows the configurator inline in Claude (3DJ's `ui://3dj/configurator` view), publishes a share link with the person's OK (public to link holders), or hands over an embeddable `<threedj-configurator>` page, using the npm runtime for Claude artifacts once published and www.3dj.app's runtime elsewhere.
- Tool reference notes the inline configurator view; `3dj-design` offers a configurator of the chosen direction; README and disclosure updated; configurator trigger evals.

## 0.3.2 — 2026-11-01

- The `3dj` MCP server now points at 3DJ's own address, `https://www.3dj.app/api/mcp`, with OAuth sign-in on 3dj.app (all five scopes requested at sign-in; HTTP 403 step-up for a missing scope). The old adaptive.ai address stays live as an alias, but people who installed an earlier version should sign in to 3dj again after updating.

## 0.3.1 — 2026-11-01

- Tool reference matches 3DJ's 23-tool server (6 public): `cad_get_starters` `index` mode and working category words, `cad_get_configurator` and `cad_publish_configurator` for live three.js configurators, Support Fins STL exports (`stl-fins`, `supportFins`), and the configurator share link. The endpoint stays on the adaptive.ai address until 3DJ's 3dj.app address is confirmed live.

## 0.3.0 — 2026-11-01

- New `3dj-concept` skill, folded in from the separate 3DJ Concept plugin: organic and sculptural concept meshes from a text prompt or a public image URL, followed to completion, checked on the bench and handed over with a workbench link. It tells people up front that text-to-3D creates an AI reference image on 3DJ's servers.
- README and disclosure updated for generation; `3dj-make` and `3dj-design` point to the skill directly; concept trigger evals added.

## 0.2.2 — 2026-11-01

- Matches 3DJ's server update of 1 November: `cad_validate_script` always builds and measures the solid, so the skills no longer hedge on it, and the free building tools' limits are documented (per-address without an account, 90 builds an hour and 500 a day with one).
- B-Rep reference covers the new language: `placeAt` joints driven by a parameter, involute gears and belt drives, sweeps along 3D curves and constraint-solved sketches, with a second live-validated example (a parametric gear pair). Notes that `partName` must match the part names the build reports.
- `cad_get_starters` filtering explained (matched against id, title and summary; 19 starters, including the new hinged-lid enclosure).

## 0.2.1 — 2026-11-01

- Claude Code asks for all five 3DJ scopes at the first sign-in (`oauth.scopes` in `.mcp.json`), so later tools don't stall on a missing scope.
- Directory listing fields in `plugin.json`: icon, documentation, support, privacy and terms URLs.

## 0.2.0 — 2026-10-31

- Uses 3DJ's new server tools: `cad_export_model` returns real STL, STEP, GLB or per-part ZIP files for B-Rep parts, and `cad_save_model` saves a part to the gallery with a workbench reopen link (also the path to a print quote). Skills choose the export format by destination and tell people that export links are public to anyone who has them.
- Tool reference updated to the live 21-tool catalogue (5 public), including `compose_design_brief` and the `/workspace?model=<id>` reopen link.

## 0.1.0 — 2026-10-31

First release of 3DJ Studio, the CAD bench of the Neuraldeep Design Studio.

- Connects the 3DJ MCP server: OpenSCAD and B-Rep starters, script validation and the evidence schema without an account; hosted OpenSCAD compile, saved models, downloads and print quote reviews with one.
- Skills: `3dj-make` (functional printable parts), `3dj-design` (three modelled directions compared at one scale, critique, development, handoff), `3dj-print` (print-readiness, orientation, slicer starting points, operator quote reviews).
- Agent: `3dj-critic`, an independent review of rendered models against the brief and design DNA.
- Free local bench (`skills/3dj-make/scripts/bench.mjs`, MIT, Node 18+): compiles OpenSCAD 2025.01 with the WebAssembly engine (downloaded once by `setup`, pinned and SHA-512 verified, install scripts disabled), reads STL and GLB too. Use it for every iteration; use `openscad_compile_model` when an official 3DJ measurement is wanted or when Node is unavailable.
- Form cookbook of 13 tested OpenSCAD patterns; package-ghost and assembled-review conventions.
- Evals: two graded cases and trigger queries.
