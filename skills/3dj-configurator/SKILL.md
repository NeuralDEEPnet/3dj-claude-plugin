---
name: 3dj-configurator
description: Build a live 3D product configurator with 3DJ, where sliders and choices rebuild the real parametric CAD model in three.js, and show it in the conversation, share it as a link, or hand over a web page to embed. Use for "make a configurator", "let customers customise this", "interactive 3D model with sliders", "product customiser for my site", "show it live in 3D", "let me play with the dimensions", or after 3dj-make or 3dj-design when the person wants others to adjust the design themselves.
---

# 3DJ Configurator: a live model people can adjust

A configurator is a B-Rep script whose `Param.*` declarations become controls. 3DJ rebuilds the real solid in the browser on every change, so what people see is the part that would be exported and printed. It is not a picture.

Tools: `../3dj-make/references/tools.md`. Language and joints: `../3dj-make/references/brep-cad.md`.

## 1 · Write a script that configures well

Start from an existing script, or from a starter: `cad_get_starters` with `index: true`, then a `category` word.

- **3–8 knobs a customer understands.** Name them the way the customer would ("Phone width", "Lid opening"), not after internals ("wall_t2"). Give every number a `unit`, a realistic `min`/`max` and a `step`. Use `Param.choice` for discrete options (sizes, screw types, styles) and `Param.bool` for features they can switch on and off.
- **Keep the rest fixed.** Clearances, minimum walls and fillet radii that keep the part printable are derived from the knobs, not exposed. A knob must never be able to produce a part that fails the print gates. Clamp derived values with `Math.max`/`Math.min`.
- **Make motion a knob.** A hinge or slide is a `placeAt` joint with its `angle` or `offset` as a `Param`, so the part moves when the slider does.
- **Named, coloured parts:** `return [{ name, shape, color }, …]`. The configurator shows them, the exploded view separates them, and the bill of materials lists them.

Validate with `cad_validate_script` at the defaults (with `preview: true` to see the rendered isometric view inline), then at the extremes of every knob with `parameters: { ... }` set to those values (and `cad_check_assembly` when parts mate or move on `placeAt` joints). Fix every failure before going on.

## 2 · Show it live

Pick A or B by where the person is. Say which one you used.

**A. In the conversation (3dj connector or this plugin's server).** Call `cad_get_configurator { code, parameters? }` (or `cad_validate_script { code, parameters?, preview: true }`). Where Claude supports interactive tool results, the live configurator appears under the call (3DJ's `ui://3dj/configurator` view), and the person can drag the sliders, toggle glass reference walls, animate joints, or download STL/STEP/GLB right there. Always set `preview: true` on `cad_validate_script` or call `cad_render_views` when you also want a static rendered PNG in the chat stream for hosts or mobile clients that do not expand MCP App iframes. The result carries the Param schema, parts, joints, BOM and measurements. Summarise those in a line, and do not paste the code back.

**B. A share link.** When the person wants others to use it, ask first, then call `cad_publish_configurator { code, name, parameters?, summary?, ui? }` (needs a 3DJ account). Give them `shareUrl` (`https://www.3dj.app/configurator/<id>`) and `openUrl`. Say plainly that **anyone with the link can open it and see the design**. Unpublished saved models stay private. To reopen one later, call `cad_get_configurator { modelId }`.

**To embed it on a website**, publish it as in B and point the person to the embed instructions on its 3DJ share page. Do not write HTML that loads scripts yourself.

## 3 · Hand over

- What the knobs are, with their ranges, plus any knob that animates a joint.
- Where it lives: inline, or `shareUrl` (public to link holders). For embedding, point to the instructions on its 3DJ share page.
- Files on request. Use `cad_export_model` with the chosen values: `stl`, `stl-fins` for breakaway supports, `step`, `glb` or `zip`. Export links are public to anyone with them. For print checks, use the 3dj-print skill.
- Honest limits. The live checks are geometry diagnostics, not strength or safety certification, and colours on screen are not material samples.
