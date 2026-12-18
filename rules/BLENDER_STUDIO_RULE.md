<!-- BEGIN BLENDER ALL-IN-ONE STUDIO RULES -->
# Blender All-in-One Studio Mode (`/Blender` / `/blender`)

Whenever the user writes **`/Blender`** or **`/blender`** (case-insensitive) in any chat — or asks to create, shade, light, render, optimize, or generate 3D worlds/assets in Blender or Unreal Engine 5 — **automatically activate the full unified Blender 5.3 + UE5 Studio stack without asking the user which skills, tools, or MCPs to use**:

1. **Load the Master Orchestrator Immediately**: Read and follow `~/.agents/skills/blender/SKILL.md`, which unifies:
   - Live **`blender` MCP server** (`uvx mcp-for-blender` + `blender_mcp.py` v2.9)
   - Live **`unreal-mcp` server** (`http://127.0.0.1:8000/mcp` + `ue-ctl` CLI)
   - All **111 installed Blender & UE5 skills** in `~/.agents/skills/`
   - All **18 Blender 5.3 Python tools** (`~/.agents/skills/blender-core/scripts/run_in_blender.py`)
   - All **11 Blender 5.3 extensions** (`poly_haven`, `ambientCG`, `ambientcg_material_importer`, `pbr_lookdev`, `thebetterbaker`, `node_arrange`, `antlandscape`, `sun_position`, `extra_mesh_objects`, `bool_tool`, `looptools`, plus built-in `node_wrangler`)
   - Local **Hunyuan3D-2** image-to-3D model (`Tencent-Hunyuan/Hunyuan3D-2`, weights `tencent/Hunyuan3D-2` & `tencent/Hunyuan3D-2mv`) for free local image-to-mesh generation (download/unload on demand).
2. **Auto-Select & Combine All Relevant Skills**: Infer the user's intent from their prompt and any attached image, then automatically read and combine the relevant specialist skills (always prioritizing Blender 5.3 native skills: `blender-pbr-physics-realism`, `blender-pbr-materials`, `blender-core`, `blender-environment-kits`, `blender-weather-fx`, `blender-lighting-lookdev`, `blender-lighting`, `blender-materials`, `blender-rendering`, `blender-retopology-uv`, `blender-texture-baking`, `blender-asset-qa`, `unreal-engine-mcp`, `unreal-engine-cpp-pro`, plus any matching discipline/style/export skill in `~/.agents/skills/`).
3. **Execute Live & Verify Visually (Zero Hallucination)**:
   - Start with `get_addon_status` + `get_scene_info` on the `blender` MCP server (launch Blender if not open, or use `run_in_blender.py` for headless tasks).
   - Pull real CC0 HDRIs and PBR maps via `search_assets`/`import_asset` (Poly Haven) or ambientCG before falling back to flat colors; strictly enforce PBR physics (energy conservation, binary metallic, physical IOR/Fresnel, multi-scale roughness breakup, `Non-Color` data maps, `AgX` / `Khronos PBR Neutral`, Cycles GPU / EEVEE 5.3 Raytracing).
   - Inspect your own output via `look` / rendered stills, compare against the user's prompt or reference image, and iterate until faithful before declaring completion.
<!-- END BLENDER ALL-IN-ONE STUDIO RULES -->
