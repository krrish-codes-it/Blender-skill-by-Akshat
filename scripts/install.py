#!/usr/bin/env python3
"""
Global Cross-Platform Installer for Blender-skill-by-Akshat.

Installs:
  1. All 111 Blender + Unreal Engine 5 skills globally into ~/.agents/skills/
     and links them into every detected AI agent (Antigravity/Gemini, Claude Code,
     OpenAI Codex, Cursor, Windsurf, OpenCode).
  2. Global /Blender trigger rules & slash commands across all detected AI agents.
  3. Blender MCP (uvx mcp-for-blender) & Unreal Engine 5.9 MCP (http://127.0.0.1:8000/mcp)
     merged cleanly into detected agent MCP configs (never overwrites other servers).
  4. ue-ctl CLI into ~/.local/bin/ue-ctl.
  5. blender_mcp.py v2.9 addon + 11 official Blender 5.3 extensions (when Blender is found).
  6. Optional: Hunyuan3D-2 local Image-to-3D model (--with-hunyuan3d).

Safe & idempotent: never deletes unrelated skills, rules, or MCP servers.
Use --dry-run to preview every action without modifying anything on disk.
"""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import platform
import shutil
import subprocess
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
HOME = pathlib.Path.home()
AGENTS_SKILLS_DIR = HOME / ".agents" / "skills"
RULE_START = "<!-- BEGIN BLENDER ALL-IN-ONE STUDIO RULES -->"
RULE_END = "<!-- END BLENDER ALL-IN-ONE STUDIO RULES -->"


def log(msg: str) -> None:
    print(msg)


def find_uvx() -> str:
    found = shutil.which("uvx")
    if found:
        return found
    for candidate in (
        "/opt/homebrew/bin/uvx",
        "/usr/local/bin/uvx",
        str(HOME / ".local" / "bin" / "uvx"),
        str(HOME / ".cargo" / "bin" / "uvx"),
    ):
        if os.path.isfile(candidate):
            return candidate
    return "uvx"


def copy_or_update_dir(src: pathlib.Path, dst: pathlib.Path, dry_run: bool) -> None:
    if dry_run:
        return
    if dst.is_symlink():
        dst.unlink()
    elif dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst, ignore=shutil.ignore_patterns(".DS_Store", "__pycache__", "*.pyc"))


def link_skill(target: pathlib.Path, link_path: pathlib.Path, dry_run: bool) -> None:
    if dry_run:
        return
    link_path.parent.mkdir(parents=True, exist_ok=True)
    if link_path.is_symlink():
        if link_path.resolve() == target.resolve():
            return
        link_path.unlink()
    elif link_path.exists():
        # Preserve non-symlink directory by replacing with updated copy
        shutil.rmtree(link_path)
    try:
        link_path.symlink_to(target)
    except OSError:
        # Windows without Developer Mode symlink permission: fall back to copy
        shutil.copytree(target, link_path)


def install_skills(dry_run: bool) -> list[str]:
    src_root = REPO_ROOT / "skills"
    skill_dirs = sorted(d for d in src_root.iterdir() if d.is_dir() and (d / "SKILL.md").exists())
    log(f"\n[1/6] Installing {len(skill_dirs)} skills globally -> {AGENTS_SKILLS_DIR}")

    if not dry_run:
        AGENTS_SKILLS_DIR.mkdir(parents=True, exist_ok=True)

    for sdir in skill_dirs:
        copy_or_update_dir(sdir, AGENTS_SKILLS_DIR / sdir.name, dry_run)

    # Link into every detected AI agent global skills folder
    agent_skill_roots = [
        ("Antigravity / Gemini CLI", HOME / ".gemini" / "config" / "skills", (HOME / ".gemini").exists()),
        ("Claude Code", HOME / ".claude" / "skills", (HOME / ".claude").exists()),
        ("OpenAI Codex", HOME / ".codex" / "skills", (HOME / ".codex").exists()),
        ("Cursor", HOME / ".cursor" / "skills", (HOME / ".cursor").exists()),
        ("Windsurf", HOME / ".codeium" / "windsurf" / "skills", (HOME / ".codeium" / "windsurf").exists()),
        ("OpenCode", HOME / ".config" / "opencode" / "skills", (HOME / ".config" / "opencode").exists()),
    ]

    for label, root, detected in agent_skill_roots:
        if not detected:
            continue
        log(f"  -> Linking {len(skill_dirs)} skills into {label}: {root}")
        for sdir in skill_dirs:
            link_skill(AGENTS_SKILLS_DIR / sdir.name, root / sdir.name, dry_run)

    return [d.name for d in skill_dirs]


def upsert_rule_file(path: pathlib.Path, rule_text: str, dry_run: bool) -> None:
    existing = path.read_text(encoding="utf-8") if path.exists() else ""
    if RULE_START in existing and RULE_END in existing:
        before = existing.split(RULE_START)[0].rstrip()
        after = existing.split(RULE_END, 1)[1].lstrip()
        parts = [p for p in (before, rule_text.strip(), after) if p]
        new_text = "\n\n".join(parts) + "\n"
        action = "Updating"
    else:
        new_text = (existing.rstrip() + "\n\n" if existing.strip() else "") + rule_text.strip() + "\n"
        action = "Adding"

    log(f"  -> {action} /Blender global rule in {path}")
    if not dry_run:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(new_text, encoding="utf-8")


def install_rules_and_commands(dry_run: bool) -> None:
    log("\n[2/6] Installing global /Blender rules & slash commands across detected AI agents")
    rule_text = (REPO_ROOT / "rules" / "BLENDER_STUDIO_RULE.md").read_text(encoding="utf-8")

    # Global instruction files
    rule_targets = [
        (HOME / ".gemini" / "GEMINI.md", (HOME / ".gemini").exists()),
        (HOME / ".claude" / "CLAUDE.md", (HOME / ".claude").exists()),
        (HOME / ".codex" / "AGENTS.md", (HOME / ".codex").exists()),
        (HOME / ".config" / "opencode" / "AGENTS.md", (HOME / ".config" / "opencode").exists()),
        (HOME / ".codeium" / "windsurf" / "memories" / "global_rules.md", (HOME / ".codeium" / "windsurf").exists()),
    ]
    for path, should_write in rule_targets:
        if should_write:
            upsert_rule_file(path, rule_text, dry_run)

    # Native slash commands where supported
    slash_body = (
        "Activate the unified Blender 5.3 + Unreal Engine 5 Master Studio.\n\n"
        "Read and follow `~/.agents/skills/blender/SKILL.md` immediately and route automatically "
        "to all required specialist skills in `~/.agents/skills/`, live `blender` MCP, `unreal-mcp` / `ue-ctl`, "
        "18 Blender 5.3 Python tools, and local Hunyuan3D-2.\n\n"
        "User request: $ARGUMENTS\n"
    )
    if (HOME / ".claude").exists():
        cmd_file = HOME / ".claude" / "commands" / "blender.md"
        log(f"  -> Writing Claude Code /blender slash command: {cmd_file}")
        if not dry_run:
            cmd_file.parent.mkdir(parents=True, exist_ok=True)
            cmd_file.write_text(slash_body, encoding="utf-8")

    if (HOME / ".codex").exists():
        prompt_file = HOME / ".codex" / "prompts" / "blender.md"
        log(f"  -> Writing Codex /prompts:blender command: {prompt_file}")
        if not dry_run:
            prompt_file.parent.mkdir(parents=True, exist_ok=True)
            prompt_file.write_text(slash_body, encoding="utf-8")

    if (HOME / ".cursor").exists():
        cursor_rule = HOME / ".cursor" / "rules" / "blender-studio.mdc"
        log(f"  -> Writing Cursor /Blender rule: {cursor_rule}")
        if not dry_run:
            cursor_rule.parent.mkdir(parents=True, exist_ok=True)
            mdc = "---\ndescription: All-in-One Blender 5.3 + UE5 Master Studio (/Blender)\nalwaysApply: false\n---\n\n" + rule_text
            cursor_rule.write_text(mdc, encoding="utf-8")


def merge_json_mcp(path: pathlib.Path, uvx_bin: str, use_server_url_key: bool, dry_run: bool) -> None:
    data: dict = {}
    if path.exists():
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            log(f"  [warn] Skipping invalid JSON at {path}")
            return

    servers = data.setdefault("mcpServers", {})
    servers["blender"] = {"command": uvx_bin, "args": ["mcp-for-blender"]}
    url_key = "serverUrl" if use_server_url_key else "url"
    servers["unreal-mcp"] = {url_key: "http://127.0.0.1:8000/mcp"}

    log(f"  -> Merging blender + unreal-mcp into {path}")
    if not dry_run:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def merge_codex_toml(path: pathlib.Path, uvx_bin: str, dry_run: bool) -> None:
    existing = path.read_text(encoding="utf-8") if path.exists() else ""
    additions = []
    if "[mcp_servers.blender]" not in existing and '[mcp_servers."blender"]' not in existing:
        additions.append(f'\n[mcp_servers.blender]\ncommand = "{uvx_bin}"\nargs = ["mcp-for-blender"]\n')
    if '[mcp_servers."unreal-mcp"]' not in existing and "[mcp_servers.unreal-mcp]" not in existing:
        additions.append('\n[mcp_servers."unreal-mcp"]\nurl = "http://127.0.0.1:8000/mcp"\n')

    if not additions:
        log(f"  -> Codex MCP config already contains blender & unreal-mcp: {path}")
        return

    log(f"  -> Appending missing MCP entries to {path}")
    if not dry_run:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(existing.rstrip() + "\n" + "".join(additions), encoding="utf-8")


def install_mcp_configs(dry_run: bool) -> None:
    uvx_bin = find_uvx()
    log(f"\n[3/6] Registering MCP servers (blender via {uvx_bin}, unreal-mcp via http://127.0.0.1:8000/mcp)")

    if (HOME / ".gemini" / "config").exists():
        merge_json_mcp(HOME / ".gemini" / "config" / "mcp_config.json", uvx_bin, False, dry_run)
    if (HOME / ".gemini" / "antigravity").exists():
        merge_json_mcp(HOME / ".gemini" / "antigravity" / "mcp_config.json", uvx_bin, True, dry_run)
    if (HOME / ".cursor").exists():
        merge_json_mcp(HOME / ".cursor" / "mcp.json", uvx_bin, False, dry_run)
    if (HOME / ".claude.json").exists() or (HOME / ".claude").exists():
        merge_json_mcp(HOME / ".claude.json", uvx_bin, False, dry_run)
    if (HOME / ".codex").exists():
        merge_codex_toml(HOME / ".codex" / "config.toml", uvx_bin, dry_run)

    if shutil.which("uvx") is None and uvx_bin == "uvx":
        log("  [note] `uvx` not found on PATH. Install `uv` so `uvx mcp-for-blender` runs:")
        log("         macOS/Linux: curl -LsSf https://astral.sh/uv/install.sh | sh")
        log("         Windows:     powershell -ExecutionPolicy ByPass -c \"irm https://astral.sh/uv/install.ps1 | iex\"")


def install_ue_ctl(dry_run: bool) -> None:
    dst = HOME / ".local" / "bin" / "ue-ctl"
    log(f"\n[4/6] Installing Unreal Engine 5.9 CLI -> {dst}")
    if not dry_run:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(REPO_ROOT / "mcp" / "cli" / "ue-ctl", dst)
        os.chmod(dst, 0o755)


def detect_blender_binary() -> str | None:
    for cand in (
        shutil.which("blender"),
        "/Applications/Blender.app/Contents/MacOS/Blender",
        r"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe",
        r"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe",
        r"C:\Program Files\Blender Foundation\Blender 5.1\blender.exe",
        r"C:\Program Files\Blender Foundation\Blender 5.0\blender.exe",
        r"C:\Program Files\Blender Foundation\Blender 4.5\blender.exe",
    ):
        if cand and os.path.isfile(cand):
            return cand
    return None


def detect_blender_addons_dirs() -> list[pathlib.Path]:
    sys_name = platform.system()
    if sys_name == "Darwin":
        base = HOME / "Library" / "Application Support" / "Blender"
    elif sys_name == "Windows":
        base = pathlib.Path(os.environ.get("APPDATA", str(HOME))) / "Blender Foundation" / "Blender"
    else:
        base = HOME / ".config" / "blender"

    if not base.exists():
        return []
    versions = sorted([d for d in base.iterdir() if d.is_dir() and d.name[0].isdigit()], reverse=True)
    return [v / "scripts" / "addons" for v in versions]


def install_blender_addon_and_extensions(dry_run: bool, skip_extensions: bool) -> None:
    log("\n[5/6] Installing Blender MCP addon & Blender 5.3 extensions")
    addon_src = REPO_ROOT / "mcp" / "blender_addon" / "blender_mcp.py"
    addon_dirs = detect_blender_addons_dirs()

    if addon_dirs:
        for adir in addon_dirs:
            dst = adir / "blender_mcp.py"
            log(f"  -> Installing blender_mcp.py -> {dst}")
            if not dry_run:
                adir.mkdir(parents=True, exist_ok=True)
                shutil.copy2(addon_src, dst)
    else:
        log("  [note] No Blender user config directory detected yet. Open Blender once, then re-run install.py.")

    blender_bin = detect_blender_binary()
    if not blender_bin:
        log("  [note] Blender executable not found on PATH/default location. Skipping automatic addon enable & extensions.")
        return

    log(f"  -> Detected Blender: {blender_bin}")
    ext_manifest = json.loads((REPO_ROOT / "mcp" / "blender_extensions.json").read_text(encoding="utf-8"))

    # Enable blender_mcp + node_wrangler + online access in user preferences
    enable_py = (
        "import bpy; "
        "bpy.context.preferences.system.use_online_access = True; "
        "bpy.ops.preferences.addon_enable(module='node_wrangler'); "
        "bpy.ops.preferences.addon_enable(module='blender_mcp'); "
        "bpy.ops.wm.save_userpref()"
    )
    if dry_run:
        log(f"  -> [dry-run] Would enable blender_mcp + node_wrangler + online access via {blender_bin}")
    else:
        try:
            subprocess.run([blender_bin, "--background", "--python-expr", enable_py], check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            log("  -> Enabled blender_mcp, node_wrangler, and online access in Blender preferences")
        except Exception as exc:
            log(f"  [warn] Could not auto-enable addons in Blender: {exc}")

    if skip_extensions:
        log("  -> Skipping Blender extensions (--skip-blender-extensions)")
        return

    ext_ids = [e["id"] for e in ext_manifest["extensions"]]
    if dry_run:
        log(f"  -> [dry-run] Would sync & install {len(ext_ids)} Blender extensions: {', '.join(ext_ids)}")
        return

    try:
        subprocess.run([blender_bin, "--command", "extension", "repo-sync-all"], check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for ext_id in ext_ids:
            res = subprocess.run(
                [blender_bin, "--command", "extension", "install", "-r", "blender_org", "-e", ext_id],
                check=False,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            status = "ok" if res.returncode == 0 else "skipped/already-installed"
            log(f"  -> Extension {ext_id}: {status}")
    except Exception as exc:
        log(f"  [warn] Extension installation note: {exc}")


def maybe_setup_hunyuan(dry_run: bool, with_hunyuan: bool) -> None:
    log("\n[6/6] Local Image-to-3D Model (Hunyuan3D-2)")
    mgr = REPO_ROOT / "ai-models" / "hunyuan3d-2" / "manage_model.py"
    if with_hunyuan:
        if dry_run:
            log(f"  -> [dry-run] Would run: python3 {mgr} download --variant single")
        else:
            subprocess.run([sys.executable, str(mgr), "download", "--variant", "single"], check=True)
    else:
        log("  -> Skipped multi-GB weight download by default (on-demand).")
        log(f"  -> To download (~5 GB): python3 {mgr} download --variant single")
        log(f"  -> To unload later:     python3 {mgr} unload")


def main() -> None:
    ap = argparse.ArgumentParser(description="Install Blender-skill-by-Akshat globally across all AI agents.")
    ap.add_argument("--dry-run", action="store_true", help="Preview all actions without modifying any files.")
    ap.add_argument("--skip-blender-extensions", action="store_true", help="Skip installing the 11 Blender extensions.")
    ap.add_argument("--with-hunyuan3d", action="store_true", help="Also clone & download Hunyuan3D-2 single-view weights (~5 GB).")
    args = ap.parse_args()

    mode = "DRY RUN" if args.dry_run else "LIVE INSTALL"
    log(f"=== Blender-skill-by-Akshat Global Installer ({mode}) ===")

    skills = install_skills(args.dry_run)
    install_rules_and_commands(args.dry_run)
    install_mcp_configs(args.dry_run)
    install_ue_ctl(args.dry_run)
    install_blender_addon_and_extensions(args.dry_run, args.skip_blender_extensions)
    maybe_setup_hunyuan(args.dry_run, args.with_hunyuan3d)

    log("\n=== Done! ===")
    log(f"Installed {len(skills)} skills + /Blender global trigger + Blender MCP + UE5 MCP + ue-ctl.")
    log("Restart your AI agent (and Blender) so MCP servers reload, then type `/Blender` anywhere!")


if __name__ == "__main__":
    main()
