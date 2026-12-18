#!/usr/bin/env python3
"""
Hunyuan3D-2 Lifecycle Manager (setup / download / status / unload).
Allows any AI agent or user to install, download weights on demand, and unload
(delete cached multi-GB weights) cleanly without committing models to Git.

Upstream Repo: https://github.com/Tencent-Hunyuan/Hunyuan3D-2
HuggingFace Weights:
  - https://huggingface.co/tencent/Hunyuan3D-2    (hunyuan3d-dit-v2-0 + hunyuan3d-vae-v2-0)
  - https://huggingface.co/tencent/Hunyuan3D-2mv  (hunyuan3d-dit-v2-mv)
"""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import shutil
import subprocess
import sys

SCRIPT_DIR = pathlib.Path(__file__).resolve().parent
MANIFEST = json.loads((SCRIPT_DIR / "model_manifest.json").read_text())
DEFAULT_DIR = pathlib.Path(os.path.expanduser(MANIFEST["default_install_dir"]))


def venv_python(install_dir: pathlib.Path) -> pathlib.Path:
    if sys.platform == "win32":
        return install_dir / ".venv" / "Scripts" / "python.exe"
    return install_dir / ".venv" / "bin" / "python"


def run(cmd: list[str], cwd: pathlib.Path | None = None) -> None:
    print("+", " ".join(str(c) for c in cmd))
    subprocess.run(cmd, cwd=str(cwd) if cwd else None, check=True)


def dir_size_gb(path: pathlib.Path) -> float:
    if not path.exists():
        return 0.0
    total = sum(f.stat().st_size for f in path.rglob("*") if f.is_file())
    return total / (1024 ** 3)


def cmd_setup(install_dir: pathlib.Path) -> None:
    if not install_dir.exists():
        install_dir.parent.mkdir(parents=True, exist_ok=True)
        run(["git", "clone", "--depth", "1", MANIFEST["upstream_repo"], str(install_dir)])
    else:
        print(f"[ok] Repo already exists at {install_dir}")

    shutil.copy2(SCRIPT_DIR / "generate_3d.py", install_dir / "generate_3d.py")
    os.chmod(install_dir / "generate_3d.py", 0o755)

    py = venv_python(install_dir)
    if not py.exists():
        if shutil.which("uv"):
            run(["uv", "venv", str(install_dir / ".venv")])
        else:
            run([sys.executable, "-m", "venv", str(install_dir / ".venv")])

    installer = ["uv", "pip", "install", "--python", str(py)] if shutil.which("uv") else [str(py), "-m", "pip", "install"]
    run(installer + ["-r", str(install_dir / "requirements.txt"), "huggingface_hub"])
    print(f"\n[done] Hunyuan3D-2 runtime ready at {install_dir}")
    print(f"Next: python3 {__file__} download --variant single")


def cmd_download(install_dir: pathlib.Path, variant: str) -> None:
    if not install_dir.exists():
        cmd_setup(install_dir)

    py = venv_python(install_dir)
    if not py.exists():
        cmd_setup(install_dir)

    targets = ["single_view"] if variant == "single" else (["multi_view"] if variant == "mv" else ["single_view", "multi_view"])
    weights_root = install_dir / "weights"
    weights_root.mkdir(parents=True, exist_ok=True)

    for key in targets:
        spec = MANIFEST["huggingface_models"][key]
        repo_id = spec["repo_id"]
        local_dir = weights_root / repo_id
        patterns = spec["files"]
        print(f"\n[download] {repo_id} (~{spec['approx_size_gb']} GB) -> {local_dir}")
        code = (
            "from huggingface_hub import snapshot_download; "
            f"snapshot_download(repo_id={repo_id!r}, local_dir={str(local_dir)!r}, allow_patterns={patterns!r})"
        )
        run([str(py), "-c", code])

    print(f"\n[done] Weights downloaded ({dir_size_gb(weights_root):.2f} GB total).")
    print(f"Generate a 3D mesh:\n  {py} {install_dir / 'generate_3d.py'} --image input.png --output output.glb")


def cmd_status(install_dir: pathlib.Path) -> None:
    weights_root = install_dir / "weights"
    print(f"Install dir : {install_dir} ({'present' if install_dir.exists() else 'not installed'})")
    print(f"Venv Python : {venv_python(install_dir)} ({'ready' if venv_python(install_dir).exists() else 'missing'})")
    print(f"Weights size: {dir_size_gb(weights_root):.2f} GB")
    for key, spec in MANIFEST["huggingface_models"].items():
        repo_dir = weights_root / spec["repo_id"]
        present = all((repo_dir / f).exists() for f in spec["files"])
        print(f"  - {key:11s} ({spec['repo_id']}): {'DOWNLOADED' if present else 'not downloaded'} ({spec['url']})")


def cmd_unload(install_dir: pathlib.Path, remove_all: bool) -> None:
    weights_root = install_dir / "weights"
    freed = dir_size_gb(weights_root)
    if weights_root.exists():
        shutil.rmtree(weights_root)
        print(f"[unload] Removed weights at {weights_root} (freed ~{freed:.2f} GB).")
    else:
        print(f"[unload] No weights found at {weights_root}.")

    if remove_all and install_dir.exists():
        total_freed = dir_size_gb(install_dir)
        shutil.rmtree(install_dir)
        print(f"[unload] Removed full Hunyuan3D-2 installation at {install_dir} (freed ~{total_freed:.2f} GB).")


def main() -> None:
    ap = argparse.ArgumentParser(description="Setup, download, inspect, or unload local Hunyuan3D-2 weights.")
    ap.add_argument("action", choices=["setup", "download", "status", "unload"])
    ap.add_argument("--dir", type=pathlib.Path, default=DEFAULT_DIR, help=f"Install directory (default: {DEFAULT_DIR})")
    ap.add_argument("--variant", choices=["single", "mv", "all"], default="single", help="Which weights to download")
    ap.add_argument("--all", action="store_true", dest="remove_all", help="With unload: also delete repo and .venv")
    args = ap.parse_args()

    install_dir = args.dir.expanduser().resolve()
    if args.action == "setup":
        cmd_setup(install_dir)
    elif args.action == "download":
        cmd_download(install_dir, args.variant)
    elif args.action == "status":
        cmd_status(install_dir)
    elif args.action == "unload":
        cmd_unload(install_dir, args.remove_all)


if __name__ == "__main__":
    main()
