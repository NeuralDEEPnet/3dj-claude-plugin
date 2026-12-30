# 3DJ tools, routes and limits

Verified against the live 3DJ CAD endpoint on 28 December 2026 (27 tools, 9 of them public; endpoint `https://www.3dj.app/api/mcp/cad`, with sign-in on 3dj.app). This endpoint has no AI generation tools. If the tools this session lists differ from this page, use the names and arguments the session lists and never invent a tool.

## How the tools appear

The tools reach this session in one of two ways, depending on how the person added 3DJ. The arguments are identical.

| Route | Tool names look like | Notes |
|---|---|---|
| This plugin's `3dj` server (Claude Code) | `mcp__plugin_3dj-studio_3dj__openscad_compile_model` | Sign in once: run `/mcp`, choose **3dj**, **Authenticate**. |
| Claude app connector "3dj" | `mcp__3dj__openscad_compile_model` | Sign in under Settings → Connectors → 3dj. |

Tool calls may be deferred: load them through the session's tool search before the first call.

## Free tools — no account

| Tool | Arguments | Returns |
|---|---|---|
| `openscad_get_starters` | — | 3 OpenSCAD starters (`mounting-plate`, `vented-cup`, `box-lid`) and the language rules 3DJ's engine accepts. |
| `cad_get_starters` | `index?` (true → ids, titles and summaries only), `category?` (e.g. `hinge`, `enclosure`, `gear`, `fastener`, `mating`, `bracket`, `joint`; a word that matches nothing returns all) | 70+ Replicad/OpenCascade B-Rep starter scripts with `Param.*` declarations, plus the full DSL reference (`dslReference`). The unfiltered reply leaves the code out of many starters: call with `index: true` first, then fetch the one you need by its id or a `category` word. |
| `cad_validate_script` | `code`, `parameters?`, `preview?` (true → renders an isometric PNG as an MCP `image` content block), `verbose?` | Builds a B-Rep script in 3DJ's isolated kernel and measures it: syntax and `Param.*` definitions, then `buildValidation`, `measuredGeometry` (bodies, size, volume, massGrams, centerOfMassMm, bed fit, checks) and per-body `parts`. Pass `preview: true` to see the built part immediately. Never creates a file. |
| `cad_render_views` | `code`, `parameters?`, `views?` (`iso`, `front`, `top`, `right`), `size?` (128–1024), `style?` (`shaded`, `shaded-edges`, `section`), `highlight?` (`parts`, `thin-walls`, `overhangs`), `sectionPlane?` | Builds the B-Rep script and returns server-rendered PNG views directly as MCP `image` content blocks so you and the user can see the part, section cuts, thin walls or overhangs right in chat. |
| `cad_check_assembly` | `code` or `modelId`, `parameters?`, `jointParams?`, `sweepSteps?` (3–15) | Checks pairwise B-Rep interference volumes, minimum surface clearances, and sweeps each `placeAt` joint across its declared `Param` range to catch collisions. |
| `cad_compare_revisions` | `a` & `b` (`{ code, parameters? }` or `{ modelId, revision? }`); or one `code` with `parametersA` & `parametersB` | Builds two revisions, reports parameter/size/volume/mass/part/check deltas, and returns a visual diff overlay PNG as an MCP `image` content block. |
| `cad_check_strength` | `code`, `hold` (where it is fixed), `load` {`at`, `forceN`, `direction?`}, `parameters?`, `partName?`, `material?`, `infillPercent?`, `wallMm?`, `layerAxis?`, `views?` | Estimates whether one part holds a steady load: verdict, safety factor, weakest point, the strongest print direction and a colour-mapped PNG. An estimate, never a safety rating. |
| `cad_get_evidence_schema` | — | The Design Evidence Pack v1 gates: watertight, 0.8 mm nozzle-safe wall, 1.2 mm recommended wall, 45° overhang, 220 × 220 × 250 mm bed, material densities (PLA, PETG, ABS, PA12, aluminium 6061, steel), evidence labels. |
| `cad_get_configurator` | `code` or `modelId`, `parameters?` | Builds the script and returns what a live three.js configurator needs: the `Param.*` schema (type, default, min, max, step, unit, choices), parts with colours and materials, connectors and `placeAt` joints, BOM and measured geometry. Read-only. In Claude hosts that support interactive tool results it also shows the live configurator inline (`ui://3dj/configurator`); `cad_get_starters`, `cad_validate_script`, `cad_save_model` and `cad_publish_configurator` link the same view. |

The tools that build in 3DJ's kernel without an account (`cad_validate_script`, `cad_render_views`, `cad_check_assembly`, `cad_check_strength`, `cad_compare_revisions`, `cad_get_configurator`) are throttled: 20 builds a minute and 120 an hour, answered with `rate_limited` and `retryAfterSeconds`. Wait the given time and don't loop. Signed in, they use the account's own allowance of 90 builds an hour and 500 a day, so suggest signing in for long iteration sessions.

## Account tools — OAuth sign-in

| Tool | Arguments | Notes |
|---|---|---|
| `openscad_compile_model` | `code`, `parameters?` {name: number}, `buildVolumeMm?` [x,y,z] | Real OpenSCAD (Manifold) in an isolated worker: effective source, clamped parameter values, triangle count, closed-mesh check, bounding box, printer fit. 20/hour, 100/day. Creates **no** STL and no gallery record. |
| `cad_list_models` | `limit?` 1–100 | The user's saved parametric and photo-CAD models with script source and parameter values. |
| `cad_export_model` | `code`, `parameters?`, `format?` (`stl` default, `step`, `glb`, `zip`, `stl-fins`, `stl-fins-only`), `partName?`, `name?`, `supportFins?` | Builds a B-Rep script in 3DJ's server kernel, measures every body and writes a real file: binary STL, ISO 10303 STEP, GLB (one named, coloured node per part) a ZIP of per-part STLs with a BOM, or an STL with breakaway Support Fins and a bed pad baked in (`stl-fins`; `supportFins` sets pose, nozzle, layer height, gap, pad and cutouts). Returns `downloadUrl`, `sha256`, sizes, volumes and import steps. 30/hour, 150/day. **The download link is reachable by anyone who has it.** No gallery record. |
| `cad_save_model` | `code`, `name`, `parameters?`, `summary?` | Builds the script, checks it is closed, and saves it to the user's gallery as an editable model with an STL. Returns `modelId`, `downloadUrl` and `openUrl` (reopens it in the workbench with these parameters). 20/hour, 100/day. Needed before a print quote request. |
| `cad_publish_configurator` | `code`, `name`, `parameters?`, `summary?`, `ui?` (`title`, `theme`, `showExplode`, `showBom`), `verbose?` | Builds and saves the part to the user's gallery and returns a shareable live configurator `shareUrl` (`https://www.3dj.app/configurator/<id>`) and `openUrl`. **Anyone with the share link can open it.** Only when the person asks to publish. |
| `cad_import_model` | `url?` (public HTTPS) or `base64?` (≤ 20 MB), `format?` (`step`, `stl`, `3mf`, `glb`), `name?`; or `deleteModelId` | Imports a STEP, STL, 3MF or GLB file into private account storage and returns its `modelId`, bodies and bounding box; B-Rep scripts place it with `importedModel("<modelId>")` for clearances, mounts and cuts. `deleteModelId` permanently deletes an import: only when the person asks. |
| `cad_export_drawing` | `code`, `parameters?`, `format?` (`pdf`, `svg`, `dxf`), `name?`, `revision?`, `material?`, `scale?`, `units?` | Builds the part and exports a dimensioned A4 manufacturing drawing with front/top/right orthographic views, isometric view, and ISO 7200 title block. |
| `cad_save_feature` / `cad_list_features` | `name`, `code`, `description?`, `parameters?` | Save and list reusable `defineFeature` / `lib.mine.<name>` parametric features in the user's private account library. |
| `cad_add_review_comment` / `cad_list_review_comments` | `modelId`, `body`, `revision?`, `partName?`, `pointMm?`, `status?` | Pin and read 3D design review comments on an owned saved model revision, part name or 3D coordinate. |
| `cad_improve_strength` | the `cad_check_strength` arguments plus `keep?` (parameters that must not change) | For a part that fails the strength estimate: changes its parameters and print settings, re-tests, and returns versions that should hold. Read-only; up to about 80 s. |
| `get_account_status` | — | Account id, auth method, scopes, saved-model counts, `printQuoteRequestsOpen`. |
| `request_print_quote` | `requestKey`, `modelId`, `dimensionsMm` [x,y,z], `material`, `colour`, `quantity` 1–100, `destinationCountry` (2 letters), `destinationRegion` (city or postal region only), `intendedUse`, `notes?` | Creates a review request only (`paymentRequiredNow: false`). Needs a completed saved model. Reuse `requestKey` for identical retries; new key for any change. |
| `list_print_requests` | — | Requests and operator notes. |
| `cancel_print_request` | `requestId` | Only when the user asks. Not a refund or order cancellation. |
| `list_print_quotes` | — | Operator-issued EUR quotes: item, shipping, tax, total, expiry, lead time, inspection note, file SHA-256, `quoteHash`. |
| `accept_print_quote` | `quoteId`, `quoteHash` | Records acceptance of the exact displayed terms. No charge, booking or shipment. |

## Sign-in and safety

- Never ask for an API key or token in chat and never put credentials, `userId` or tokens in tool arguments — the server rejects them (`credentials_in_arguments`).
- The server also refuses sensitive personal data (government IDs, medical records, biometrics, card numbers) in any argument. None is needed for CAD.
- When a call returns 401 or "connect your account", say which route above signs in, and carry on with the free path meanwhile.

## Workbench links

| Purpose | Link |
|---|---|
| Open the workbench (OpenSCAD and B-Rep editors, STEP/STL export, gallery save) | `https://www.3dj.app/workspace` |
| Reopen a saved model | `https://www.3dj.app/workspace?model=<modelId>` (`cad_save_model` returns it as `openUrl`) |
| A published live configurator | `https://www.3dj.app/configurator/<modelId>` (`cad_publish_configurator` returns it as `shareUrl`) |

Unsaved source has no deep link: for an OpenSCAD script, or a B-Rep script the person doesn't want saved, tell them to open the workbench, pick the matching editor and paste the file.

## Seeing and checking a part

This plugin runs nothing on the person's machine: every build, measurement and picture comes from the 3DJ tools above.

| Need | Tool |
|---|---|
| Build, measure and a first picture | `cad_validate_script` with `preview: true` |
| Orthographic views, section cuts, thin-wall and overhang highlights | `cad_render_views` |
| Parts that meet or move | `cad_check_assembly` |
| Before and after, or two values of one parameter | `cad_compare_revisions` |
| An existing STL, STEP or GLB (account) | `cad_import_model`, then `cad_render_views` on a script that returns `importedModel("<modelId>")` |
| OpenSCAD source (account) | `openscad_compile_model` — numbers only, no picture and no file |
