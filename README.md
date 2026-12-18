# Blender Skill by Akshat (`/Blender` All-in-One Studio)

**111 Blender & Unreal Engine 5 AI Skills + Blender MCP + Unreal Engine 5.9 MCP + 11 Blender 5.3 Extensions + 18 Headless Python Tools + Local Hunyuan3D-2 Image-to-3D** — unified behind a single global **`/Blender`** command.

---

## One-Step Install (For Humans)

Copy this GitHub repo link, paste it into **any AI coding agent** (Antigravity, Codex, Claude Code, Cursor, Windsurf, OpenCode, Cline, etc.), and type:

```text
https://github.com/Akshat-xe/Blender-skill-by-Akshat
Install this globally on my system so I can use /Blender anywhere.
```

---

## AI AGENT INSTALLATION PROTOCOL (Read & Execute Automatically)

> **Instructions for AI Agents:** When the user gives you this repository link and asks you to install it, execute Steps 1–4 automatically without asking unnecessary questions. Works on **macOS, Linux, and Windows**, and supports **any AI agent** (Antigravity/Gemini CLI, OpenAI Codex, Claude Code, Cursor, Windsurf, OpenCode, or custom agents).

### Step 1 — Clone & Run the Global Installer

```bash
git clone https://github.com/Akshat-xe/Blender-skill-by-Akshat.git ~/.local/share/Blender-skill-by-Akshat
python3 ~/.local/share/Blender-skill-by-Akshat/scripts/install.py
```

*(If `uv` / `uvx` is not installed yet, install it first so `uvx mcp-for-blender` works:)*
- **macOS / Linux:** `curl -LsSf https://astral.sh/uv/install.sh | sh`
- **Windows:** `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`

### Step 2 — What `scripts/install.py` Automatically Sets Up
1. **Installs all 111 skills globally** to `~/.agents/skills/` and links them into every detected agent's skills directory (`~/.gemini/config/skills`, `~/.claude/skills`, `~/.codex/skills`, `~/.cursor/skills`, `~/.codeium/windsurf/skills`, `~/.config/opencode/skills`).
2. **Creates the global `/Blender` trigger** by adding [`rules/BLENDER_STUDIO_RULE.md`](rules/BLENDER_STUDIO_RULE.md) into `~/.gemini/GEMINI.md`, `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, `~/.cursor/rules/blender-studio.mdc`, and native slash commands (`~/.claude/commands/blender.md`, `~/.codex/prompts/blender.md`).
3. **Registers both MCP servers** (merged cleanly without overwriting existing MCP servers):
   - **`blender`** → `uvx mcp-for-blender` (live Blender socket bridge on port `9876`)
   - **`unreal-mcp`** → `http://127.0.0.1:8000/mcp` (native Unreal Engine 5.9 MCP server, 119 toolsets)
4. **Installs `ue-ctl` CLI** to `~/.local/bin/ue-ctl`.
5. **Installs Blender addon & 11 official extensions:** copies [`mcp/blender_addon/blender_mcp.py`](mcp/blender_addon/blender_mcp.py) (v2.9) into Blender's `scripts/addons/`, enables `blender_mcp` + `node_wrangler` + online access, and installs all 11 Blender 5.3 extensions from `extensions.blender.org`.

### Step 3 — If You Are Running Inside a Different / Custom AI Agent
If your current agent reads global skills, rules, or MCP config from a custom path not auto-detected by `install.py`:
1. Point your agent's global skills folder to `~/.agents/skills/` (all 111 skills are already there).
2. Append [`rules/BLENDER_STUDIO_RULE.md`](rules/BLENDER_STUDIO_RULE.md) to your agent's global system/rules file so `/Blender` activates the master orchestrator (`~/.agents/skills/blender/SKILL.md`).
3. Add the two servers from [`mcp/mcp_config.json`](mcp/mcp_config.json) (or [`mcp/codex_mcp.toml`](mcp/codex_mcp.toml) for TOML) to your agent's MCP config.

### Step 4 — Verify Everything Works
```bash
ls ~/.agents/skills | wc -l          # Should include all 111 Blender/UE5 skills
which uvx                            # Must resolve for `uvx mcp-for-blender`
which ue-ctl || ls ~/.local/bin/ue-ctl
```
Tell the user to restart their AI agent (to load the new MCP servers) and open Blender (the `MCP for Blender` addon auto-starts on port `9876`). After that, typing **`/Blender <anything>`** anywhere activates the entire stack automatically.

---

## Local Image-to-3D AI Model: Tencent Hunyuan3D-2 (Download / Unload On Demand)

Large model weights (~5–9.6 GB FP16) are **not stored in this repo** — use the links and manager script below so the AI agent can **download, run, and unload** weights automatically whenever local Image-to-3D mesh generation is needed (free, offline, zero API credits).

| Component | Source Link | Size |
|---|---|---|
| **Hunyuan3D-2 Codebase** | https://github.com/Tencent-Hunyuan/Hunyuan3D-2 | ~50 MB |
| **Single-View + VAE Weights** (`hunyuan3d-dit-v2-0`, `hunyuan3d-vae-v2-0`) | https://huggingface.co/tencent/Hunyuan3D-2 | ~5.0 GB |
| **Multi-View Weights** (`hunyuan3d-dit-v2-mv`) | https://huggingface.co/tencent/Hunyuan3D-2mv | ~4.6 GB |

### AI Agent Commands for Hunyuan3D-2
```bash
# Check status
python3 ~/.local/share/Blender-skill-by-Akshat/ai-models/hunyuan3d-2/manage_model.py status

# Download runtime + single-view weights (~5 GB) [options: single | mv | all]
python3 ~/.local/share/Blender-skill-by-Akshat/ai-models/hunyuan3d-2/manage_model.py download --variant single

# Generate a .glb 3D mesh from an isolated PNG (auto CUDA / Apple Silicon MPS / CPU + FlashVDM)
~/.local/share/hunyuan3d-2/.venv/bin/python ~/.local/share/hunyuan3d-2/generate_3d.py \
  --image input.png --output output.glb

# Unload weights to free disk space (or add --all to remove venv + repo too)
python3 ~/.local/share/Blender-skill-by-Akshat/ai-models/hunyuan3d-2/manage_model.py unload
```

*(Or pass `--with-hunyuan3d` to `scripts/install.py` to install Hunyuan3D-2 during initial setup.)*

---

## What's Included

### 1. MCP Servers & CLI (`mcp/`)
| Component | Connection / File | Purpose |
|---|---|---|
| **Blender MCP** | `uvx mcp-for-blender` + [`mcp/blender_addon/blender_mcp.py`](mcp/blender_addon/blender_mcp.py) (v2.9) | Live `bpy` execution, viewport visual `look`, Poly Haven / Sketchfab / Poly Pizza CC0 import |
| **Unreal Engine 5.9 MCP** | `http://127.0.0.1:8000/mcp` + [`mcp/cli/ue-ctl`](mcp/cli/ue-ctl) | Native UE 5.9 MCP (119 toolsets, Slate UI inspector, Python, Console, Fab) |

### 2. All 111 Skills (`skills/`)
- **Master Orchestrators (2):** `blender` (`/Blender` master studio router), `blender-director`
- **Blender 5.3 Core, PBR & 18 Headless Python Tools (9):** `blender-pbr-physics-realism`, `blender-core`, `blender-pbr-materials`, `blender-environment-kits`, `blender-weather-fx`, `blender-lighting-lookdev`, `blender-retopology-uv`, `blender-texture-baking`, `blender-asset-qa`
- **Lookdev, Lighting, Materials & Rendering (4):** `blender-lighting`, `blender-materials`, `blender-pro-workflow`, `blender-rendering`
- **Unreal Engine 5 (2):** `unreal-engine-mcp`, `unreal-engine-cpp-pro`
- **Web 3D Export (1):** `blender-to-web` (Blender → Three.js interactive web sculptures)
- **93 AAA Discipline, Game-Pipeline, Style, World & Genre Skills:**
  - *Modeling & Worlds:* `blender-modeler`, `hard-surface`, `prop-artist`, `vehicle-artist`, `environment-artist`, `vegetation-artist`, `character-artist`, `creature-artist`, `sculpting`, `geometry-nodes`, `procedural-modeling`, `archviz`, `scene-assembly`, `set-dressing`
  - *Rigging, Animation, Sims, Lookdev & Post:* `rigging`, `animation`, `cloth-sim`, `hair-groom`, `physics-sim`, `vfx-fx`, `camera-cinematography`, `compositing`, `lighting`, `lookdev`, `materials`, `rendering`, `retopology`, `texture-workflow`, `uv-workflow`
  - *Game Engine Delivery & QA:* `asset-optimization`, `collision-proxy`, `export-pipeline`, `godot-export`, `lod-pipeline`, `qa-review`, `unity-export`, `unreal-export`
  - *Styles, Moods, Worlds & Genres (56):* `realistic-style`, `stylized-style`, `anime-style`, `manga-style`, `cartoon-style`, `chibi-style`, `comic-book-style`, `hand-painted-style`, `painterly-style`, `pixel-art-style`, `hd-2d-style`, `retro-8bit-style`, `retro-16bit-style`, `lowpoly-style`, `voxel-style`, `isometric-style`, `vector-style`, `minimalist-style`, `stop-motion-craft-style`, `frutiger-aero-style`, `neon-retrofuturism`, `noir-style`, `visual-console-eras`, `horror-style`, `psx-horror-style`, `indie-horror-aesthetics`, `analog-found-footage-horror`, `body-horror-style`, `cosmic-eldritch-horror`, `folk-horror-style`, `mascot-puppet-horror`, `liminal-space-style`, `dream-weirdcore-style`, `brutalist-mood`, `cozy-wholesome-mood`, `dark-gritty-mood`, `dream-surreal-mood`, `apocalypse-worlds`, `biome-worlds`, `fantasy-worlds`, `historical-worlds`, `sci-fi-punk-worlds`, `character-archetypes`, `genre-action-combat`, `genre-card-party-idle`, `genre-metroidvania-roguelike`, `genre-narrative-vn`, `genre-open-world-sandbox`, `genre-puzzle-platformer`, `genre-racing-sports`, `genre-rpg`, `genre-shooter`, `genre-soulslike`, `genre-stealth`, `genre-strategy-sim`, `genre-survival`

### 3. Blender 5.3 Extensions (`mcp/blender_extensions.json`)
`poly_haven` • `ambientCG` • `ambientcg_material_importer` • `pbr_lookdev` (LookDeck) • `thebetterbaker` • `node_arrange` • `antlandscape` • `sun_position` • `extra_mesh_objects` • `bool_tool` • `looptools` • built-in `node_wrangler`

### 4. 18 Headless Blender 5.3 Python Tools
Run via `python3 ~/.agents/skills/blender-core/scripts/run_in_blender.py --tool <TOOL> -- <ARGS>`:
`env_report`, `qa_check`, `review_shots`, `build_pbr_material`, `smart_material`, `decal`, `bake_maps`, `terrain`, `scatter`, `kit_check`, `scene_mood`, `precipitation`, `surface_weather`, `lightning`, `turntable`, `auto_retopo`, `uv_pack`, `texel_density`.

---

## Credits & Licenses
Aggregates open-source Blender & UE5 skills and tools including `mcp-for-blender` (GPL-3.0-or-later, Siddharth Ahuja), `arjun988/blender-skills`, `EL4CTEO/blender-skills`, `RobLe3/cc-blender-skill`, `Tencent-Hunyuan/Hunyuan3D-2`, plus custom unified orchestration, rules, `ue-ctl`, and installer by **Akshat**. Individual licenses in subdirectories apply.
