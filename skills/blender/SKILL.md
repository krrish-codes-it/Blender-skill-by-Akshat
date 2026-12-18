---
name: blender
description: All-in-one Blender 5.3 + Unreal Engine 5 Master Studio orchestrator (/Blender or /blender). Automatically unifies and activates the live Blender MCP server (mcp-for-blender), Unreal Engine 5.9 native MCP (unreal-mcp + ue-ctl), all 111 installed Blender & UE5 skills, all 18 Blender 5.3 headless Python tools, all 11 Blender 5.3 PBR & world-generation extensions (Poly Haven, ambientCG, LookDeck, Node Wrangler, A.N.T.Landscape, Sun Position), local Hunyuan3D-2 image-to-3D generation, Cycles GPU / EEVEE Raytracing, and zero-hallucination PBR workflows from a single prompt.
license: MIT
metadata:
  author: Akshat-xe
  version: "1.1.0"
  blender-target: "5.3"
  triggers: /Blender, /blender, Blender, 3D scene, world generation, PBR material, photoreal render, Blender MCP, Unreal Engine, UE5, Hunyuan3D
---

# All-in-One Blender 5.3 + UE5 Master Studio (`/Blender`)

When invoked via `/Blender`, `/blender`, or any Blender / 3D / UE5 asset request, **automatically combine the live Blender MCP server, Unreal Engine 5 MCP (when targeting UE5), Blender 5.3 extensions, headless Python tools, local Hunyuan3D-2 (when generating meshes from images), and the right specialist skills from all 111 installed skills** — never ask the user to name skills, pick engines, or repeat instructions.

---

## 1. Execution Backbone (Always Live-First, Headless-Ready)

### A. Live Blender MCP (`blender` — `mcp-for-blender` + `blender_mcp.py` v2.9)
- **Step 1 (Always):** Call `get_addon_status` and `get_scene_info` to inspect the running Blender session.
  - If Blender is not running yet, launch it (`open -a Blender` on macOS, `blender` on Linux, or Blender executable on Windows — `blender_mcp` auto-starts its socket server on port `9876`) OR run headless via `run_in_blender.py` for background/batch builds.
- **Core Live Tools:**
  - `execute_blender_code` — Full Blender 5.3 `bpy` scripting (geometry, shaders, lighting, camera, renders).
  - `look` — Capture viewport/angle renders to visually verify geometry, scale, materials, and lighting (**use aggressively — never guess visually**).
  - `search_assets` / `import_asset` — Pull **free CC0 Poly Haven** HDRIs, photoscanned PBR textures, and models (plus Sketchfab / Poly Pizza). Always normalize imported object scale & floor placement using `world_bounding_box`.
  - **Paid/Credit Tools (ask first before spending credits):** `generate_3d`, `generate_gaussian_world`, `generate_image`, `generate_video`, `render_cloud`. Prefer local **Hunyuan3D-2** for free local image-to-3D mesh generation!

### B. Live Unreal Engine 5.9 MCP (`unreal-mcp` + `ue-ctl`)
- Endpoint: `http://127.0.0.1:8000/mcp` (native UE 5.9 MCP server, 119 toolsets).
- CLI fallback: `ue-ctl status`, `ue-ctl py "..."`, `ue-ctl call <Toolset.Tool> '{...}'`.
- Read `unreal-engine-mcp` and `unreal-engine-cpp-pro` whenever exporting to or directly controlling Unreal Engine 5.

### C. Local Image-to-3D AI Model (Hunyuan3D-2)
- Upstream Repo: `https://github.com/Tencent-Hunyuan/Hunyuan3D-2`
- HuggingFace Weights:
  - Single-view + VAE: `tencent/Hunyuan3D-2` (`hunyuan3d-dit-v2-0`, `hunyuan3d-vae-v2-0`)
  - Multi-view: `tencent/Hunyuan3D-2mv` (`hunyuan3d-dit-v2-mv`)
- Use `ai-models/hunyuan3d-2/manage_model.py download` to fetch weights on demand, `generate_3d.py` to turn isolated PNGs into `.glb` meshes (auto-selects CUDA / Apple Silicon MPS / CPU + FlashVDM), and `manage_model.py unload` to delete cached weights and reclaim disk space when done.

### D. 18 Installed Blender 5.3 Python Tools (`EL4CTEO/blender-skills`)
Runner: `python3 ~/.agents/skills/blender-core/scripts/run_in_blender.py --tool <TOOL> -- <ARGS>` (or import directly inside `execute_blender_code` by adding `~/.agents/skills/<skill>/scripts` to `sys.path`):
- **Core & QA:** `env_report` (`blender-core`), `qa_check`, `review_shots` (`blender-asset-qa`)
- **PBR & Textures:** `build_pbr_material`, `smart_material`, `decal` (`blender-pbr-materials`), `bake_maps` (`blender-texture-baking`)
- **World Generation & Weather:** `terrain`, `scatter`, `kit_check` (`blender-environment-kits`), `scene_mood`, `precipitation`, `surface_weather`, `lightning` (`blender-weather-fx`)
- **Lookdev, UV & Retopo:** `turntable` (`blender-lighting-lookdev`), `auto_retopo`, `uv_pack`, `texel_density` (`blender-retopology-uv`)

### E. Enabled Blender 5.3 Preferences & Extensions
- **Hardware:** Cycles **GPU** (Metal on Apple Silicon, OptiX/CUDA on NVIDIA, HIP on AMD, CPU fallback) + OpenImageDenoise; Online Access = `True`.
- **CC0 Remote Asset Libraries:** `poly_haven` (Poly Haven Lite), `ambientCG` (ambientCG Lite), `ambientcg_material_importer` (AmbientCG Material Importer).
- **PBR & Shader Addons:** `node_wrangler` (built-in), `pbr_lookdev` (LookDeck), `thebetterbaker` (The Better Baker), `node_arrange`.
- **World & Modeling Addons:** `antlandscape` (A.N.T.Landscape), `sun_position`, `extra_mesh_objects`, `bool_tool`, `looptools`.

---

## 2. Automatic All-Skills Routing (Read On Demand, Zero User Prompting)

Automatically load and combine the exact specialist skills needed for the user's prompt from `~/.agents/skills/`. **Tier 1 (Blender 5.3 native) ALWAYS overrides outdated Blender 3.x/4.x API syntax from Tier 2.**

### Tier 1 — Authoritative Blender 5.3 Core (Auto-Apply as Needed)
| Need in User Prompt | Skill to Read & Apply |
|---|---|
| **Any photoreal / PBR / reference image task** | `blender-pbr-physics-realism` + `blender-pbr-materials` |
| **Blender 5.3 API edge cases / headless CLI** | `blender-core` (`references/api-changes-5x.md`) |
| **World generation, landscapes, biomes, scatter** | `blender-environment-kits` + `blender-weather-fx` |
| **Studio lighting, HDRI, 3-point, practicals** | `blender-lighting-lookdev` + `blender-lighting` |
| **Colored glass, skin, velvet, wood, emission recipes** | `blender-materials` |
| **Cycles / EEVEE 5.3 render presets & AgX** | `blender-rendering` + `blender-pro-workflow` |
| **UV unwrapping, retopology, texel density** | `blender-retopology-uv` |
| **Baking procedural/high-poly to PBR maps** | `blender-texture-baking` |
| **Automated mesh/UV/render QA checks** | `blender-asset-qa` |
| **Unreal Engine 5 live control & C++** | `unreal-engine-mcp` + `unreal-engine-cpp-pro` |
| **Interactive Blender → Three.js web export** | `blender-to-web` |

### Tier 2 — Specialized Disciplines, Styles & Engine Exports (`~/.agents/skills/`)
Automatically read whenever the prompt matches (always translate any older `bpy` syntax to Blender 5.3 rules in Section 3):
- **Orchestration & Modeling:** `blender-director`, `hard-surface`, `blender-modeler`, `prop-artist`, `vehicle-artist`, `environment-artist`, `vegetation-artist`, `character-artist`, `creature-artist`, `sculpting`, `geometry-nodes`, `procedural-modeling`, `archviz`, `scene-assembly`, `set-dressing`
- **Rigging, Animation, Sims, Camera, Comp:** `rigging`, `animation`, `cloth-sim`, `hair-groom`, `physics-sim`, `vfx-fx`, `compositing`, `camera-cinematography`
- **Game Engine Delivery:** `asset-optimization`, `lod-pipeline`, `collision-proxy`, `export-pipeline`, `unreal-export`, `unity-export`, `godot-export`, `qa-review`
- **Art Direction / Styles:** `realistic-style` *(default for photos & realism)*, `stylized-style`, `anime-style`, `horror-style`, `lowpoly-style`, `psx-horror-style`, `isometric-style`, `voxel-style`, `cartoon-style`, plus any matching mood/world/genre skill (`biome-worlds`, `fantasy-worlds`, `sci-fi-punk-worlds`, `apocalypse-worlds`, `historical-worlds`, `brutalist-mood`, `dark-gritty-mood`, `cozy-wholesome-mood`, `liminal-space-style`, `noir-style`, etc.).

---

## 3. Mandatory Blender 5.3 & Zero-Hallucination PBR Standards

Every `/Blender` execution MUST obey these verified Blender 5.3 rules:

1. **Real-World Scale First:** `1 Blender unit = 1 meter`. Verify object dimensions against reality before detailing.
2. **Blender 5.3 `bpy` Safety:**
   - Look up shader nodes by type (`next(n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')`), never localized names.
   - Use a safe `set_input(node, name, value)` iterator helper (handles Blender 5.x `enabled=False` sockets like `Subsurface IOR` and `Weight`).
   - Do not depend on deprecated `mat.use_nodes = True`; use `ShaderNodeMix` (`data_type='RGBA'`) instead of `ShaderNodeMixRGB`.
   - Use `'BLENDER_EEVEE'` (never `'BLENDER_EEVEE_NEXT'`) with `scene.eevee.use_raytracing = True` + `use_fast_gi = True` for real-time PBR, or `'CYCLES'` + GPU (`METAL` / `OPTIX` / `CUDA` / `HIP`) + `OPENIMAGEDENOISE` for photoreal renders.
   - Set color management to `AgX` (or `Khronos PBR Neutral` for strict albedo matching) — **never `Standard`**.
3. **Strict PBR Physics (Never Fake Lighting):**
   - **Binary Metallic:** `0.0` (dielectric) or `1.0` (bare metal); metals encode F0 reflectance in linear `Base Color`.
   - **Fresnel & IOR:** Keep `Specular IOR Level = 0.5` and set physical `IOR` (`1.333` water, `1.45–1.55` plastic/wood/glass/stone, `2.418` diamond).
   - **Roughness Breakup:** Never leave uniform flat roughness; use real CC0 maps from **Poly Haven / ambientCG** first, or multi-scale procedural breakup + `Diffuse Roughness` (Oren-Nayar) on chalky/plaster/concrete surfaces.
   - **Color Spaces:** `Base Color` / `Emission` → `sRGB`; `Roughness` / `Metallic` / `Normal (+Y OpenGL)` / `Displacement` / `AO` / `ORM` → **`Non-Color`**.
   - **Blender 5.3 Features:** Use `Thin Wall = True` for single-pane window glass/leaves/paper; use native `Transmission Dispersion Scale` + `Abbe Number` for crystals/gems; use `Volume Absorption` (not tinted `Base Color`) + `transmission_bounces >= 16` for thick colored glass.
4. **Canonical Build & Visual Verification Loop (Mandatory):**
   - **Phase 1 — Understand & Deconstruct:** Infer the user's complete goal. If a reference image is provided, break down silhouette/proportions, camera lens/angle, lighting direction/Kelvin, and every surface's PBR properties.
   - **Phase 2 — Blockout & Camera Lock:** Establish real-world scale, terrain/environment, primary silhouettes, and camera framing first.
   - **Phase 3 — Lighting & World:** Set up Poly Haven HDRI / physical Sun + Sky / subject-class lighting before final shading.
   - **Phase 4 — Geometry, UVs & Real PBR Materials:** Refine meshes, add bevels/detail, pull CC0 Poly Haven/ambientCG maps or build layered Principled BSDF v2 materials (`smart_material` / `LookDeck`), and tune roughness/bump/displacement.
   - **Phase 5 — Visual Look Loop (Zero Hallucination):** Call `look` (or `review_shots` / Cycles render) from hero + alternate angles, inspect the actual rendered pixels against the prompt/reference image, fix every visual flaw, and re-verify before reporting done.

---

## 4. Production Game-Asset Optimization Pipeline (UE5 / Cross-Platform Standard)

Automatically activate this pipeline whenever optimizing game props, weapons, furniture, or environment kits (combining `asset-optimization`, `blender-texture-baking`, `blender-retopology-uv`, `lod-pipeline`, `collision-proxy`, `blender-asset-qa`, and `unreal-export`):

### Step 1 — Topology & Hierarchy Optimization
1. **Backup First:** Duplicate the untouched high/source mesh into a disabled collection (`BACKUP_Original`) inside the `.blend` before destructive steps.
2. **Collapse Hierarchy Bloat:** Apply transforms (`Location/Rotation/Scale = 1.0`, clean pivot, `+X` forward for UE5 weapons/props), join static parts into one object (`SM_<AssetName>`), and delete redundant empty wrappers.
3. **Weld & Strip Dead Data:** Merge duplicate vertices (`Remove Doubles` ~`0.0001 m`, preserving sharp/UV seams), delete interior/unseen contact faces, and remove unused extra UV layers (`UVMap.001`, etc.).
4. **Localize & Dissolve Non-Silhouette Geometry:**
   - Keep extra loops local to silhouette/bevel regions; redirect edge flow instead of running full-length loops.
   - Dissolve coplanar/non-silhouette edges (`Limited Dissolve` / `Decimate PLANAR` delimited by `UV`/`SEAM`/`SHARP`, plus silhouette-preserving `COLLAPSE` where needed) — always verify silhouette stays intact.
   - Keep distinct manufactured sub-parts (antennas, vents, rails, grips, bolts) as disconnected mesh islands inside the same object (delete unseen back/bottom caps and let baked AO ground the seam).
5. **Pre-Bake Triangulation (Mandatory):** Apply a `Triangulate` modifier (`Beauty` / `Fixed`) **BEFORE baking** so tangent-space normal diagonals are 100% locked and deterministic across Blender, glTF, and Unreal Engine 5.

### Step 2 — Single-Atlas Baking & ORM Channel Packing (Cycles)
1. **Draw-Call Consolidation:** Consolidate all opaque materials down to **1 single baked material** (`MAT_<AssetName>`) sharing one non-overlapping UV atlas (>75% pack efficiency).
   - *Translucent Glass/Optics Rule:* Keep tiny see-through scope lenses/glass as a **0-texture mathematical glass shader** (`0 bytes VRAM`) so the opaque weapon/prop body never pays translucent overdraw in UE5.
2. **Shared-Target Multi-Material / High-to-Low Bake (8-bit PNGs):**
   - *Blender 5.3 Bake Safety Rule:* Always set `img.colorspace_settings.name` (`'sRGB'` or `'Non-Color'`) **BEFORE** `bpy.ops.object.bake()` — setting `colorspace_settings.name` AFTER baking triggers an internal reload that zeroes the unsaved buffer to black!
   - **Base Color (`EMIT`):** Bake to one shared `sRGB` image (`T_<Asset>_BaseColor.png`).
   - **Tangent-Space Normal (`NORMAL`, OpenGL `+Y`):** Bake `Non-Color` normal map (`T_<Asset>_Normal.png`) onto the triangulated low mesh.
   - **Channel-Packed ORM (`EMIT` via `Combine Color`):** Pack 3 grayscale maps into ONE `Non-Color` RGB image (`T_<Asset>_ORM.png`) — **`R = Ambient Occlusion`**, **`G = Roughness`**, **`B = Metallic`**. Rewire in Blender with **`Separate Color`** (`G -> Roughness`, `B -> Metallic`, `R -> glTF Material Output Occlusion`) for automatic glTF 2.0 / UE5 ORM recognition.

### Step 3 — Compositor Diamond-Sharpen Bonus Pass (2K Quality at 1K VRAM)
- Run Blender's Compositor on the baked Base Color texture: set render resolution = texture resolution, set **Color Management → `Standard`**, insert **`Filter → Diamond Sharpen`** at subtle strength (`0.15–0.30`), save the sharpened 8-bit PNG, then restore `AgX`.

### Step 4 — LODs, Collision & Visual Before/After Gate
- Generate UE5 LODs (`SM_<Asset>_LOD1` ~50% tris, `SM_<Asset>_LOD2` ~25% tris) in a hidden `COL_LODs` collection and simple `UCX_` collision proxies for static props.
- Render **BEFORE vs AFTER** hero & close-up Cycles views, visually inspect pixel-for-pixel, and verify `.glb` / `.fbx` size, draw-call count, vertex count, and VRAM savings before delivery.
