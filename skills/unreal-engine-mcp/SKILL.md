---
name: unreal-engine-mcp
description: Direct programmatic Unreal Engine 5.9 control via Epic's native MCP server (119 toolsets) and ue-ctl CLI. Use whenever creating/editing UE5 levels, actors, Blueprints, Materials, PCG, Niagara, GAS, Animations, Fab imports, running Unreal Python, or clicking Unreal Editor UI buttons directly without screenshots.
---

# Unreal Engine 5.9 Direct MCP Control

Control Unreal Engine 5.9 natively through its built-in **Model Context Protocol** server (`http://127.0.0.1:8000/mcp`) using **direct tool calls and code** — zero screenshots, zero coordinate guessing, minimal tokens.

## Prerequisites & Connection

- **Endpoint:** `http://127.0.0.1:8000/mcp` (Streamable HTTP, server name `unreal-mcp`).
- **Auto-start:** Enabled by default in UE 5.9 (`bAutoStartServer=True`). If port `8000` was briefly busy during project handoff from the Project Browser, start it in-editor via **Edit → Editor Preferences → AgenticWorkflows → Model Context Protocol → Start Server**.
- **Two access paths (same live server):**
  1. **Native MCP meta-tools** (`unreal-mcp` server): `list_toolsets`, `describe_toolsets`, `describe_tools`, `call_tool`.
  2. **Terminal CLI (`ue-ctl`)**: Use when MCP tools are not loaded in the current session or for fast shell chaining.

## Core Execution Loop (Lazy, Token-Tight)

1. **Pick the exact toolset** from [`references/toolsets-index.md`](references/toolsets-index.md) (all 119 UE 5.9 toolsets indexed by domain) — skip `list_toolsets` when you already know the domain.
2. **Discover tool names once:** `describe_toolsets(toolset_names=[...], include_schemas=false)` (or `ue-ctl describe <Toolset>`).
3. **Inspect schema only for the tool you need:** `describe_tools(tool_names=["Toolset.Tool"])` (or `ue-ctl schema Toolset.Tool`).
4. **Execute directly:** `call_tool(toolset_name="...", tool_name="...", arguments={...})` (or `ue-ctl call Toolset.Tool '{...}'`).

## Choosing the Fastest Direct Path

- **Batch / multi-step scene, asset, or property edits → Python in 1 round trip:**
  Call `editor_toolset.toolsets.python_scripting.PythonScriptingTools.execute_python` (or `ue-ctl py "..."`). Call `read_me` once per session to check LUF/FRU coordinate conventions and async `await call_tool(...)` composition; use `search_symbols` / `get_symbol` before guessing `unreal.*` APIs.
- **Direct Editor UI buttons, menus, dialogs (zero screenshots) → Slate Inspector:**
  1. `SlateInspectorToolset.SlateInspectorToolset.Snapshot(Ref="", MaxDepth=6)` (`ue-ctl ui-snapshot`) to get window refs.
  2. `Observe(Ref=<window_ref>)` (`ue-ctl ui-observe <ref>`) before deep interaction; `Unobserve` when finished.
  3. `Snapshot(Ref=<window_ref>)` to read exact button/field refs, then `Click(Ref=...)` (`ue-ctl ui-click <ref>`) or `FillForm(...)` directly.
- **Engine CVars & exec commands → Console:**
  `Engine.ConsoleSubsystem.RunConsoleCommand(Command="...")` (`ue-ctl cmd "stat fps"`).
- **Fab asset search & import → Fab Toolset:**
  `FabToolset.FabToolset` directly inside Unreal.
- **Built-in Epic workflow recipes → Agent Skills:**
  `ToolsetRegistry.AgentSkillToolset` exposes Epic's own UE 5.9 editor skills (lighting, materials, blueprints, actor placement, UMG).

## Quick `ue-ctl` Reference

```bash
ue-ctl status                                   # Verify connection & toolset count
ue-ctl toolsets blueprint                       # Filter live toolsets
ue-ctl describe EditorToolset.ActorToolset      # List tools in a toolset
ue-ctl schema EditorToolset.ActorToolset.Spawn  # Exact JSON schema
ue-ctl call <Toolset.Tool> '{"arg":"val"}'      # Execute any tool directly
ue-ctl py "import unreal; len(unreal.EditorLevelLibrary.get_all_level_actors())"
ue-ctl cmd "stat fps"                           # Run console command
ue-ctl ui-snapshot                              # Read live Slate widget refs
ue-ctl ui-click <ref>                           # Click editor button directly
```
