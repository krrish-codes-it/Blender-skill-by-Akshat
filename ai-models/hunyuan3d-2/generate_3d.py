#!/usr/bin/env python3
"""
Local Cross-Platform (CUDA / Apple Silicon MPS / CPU) Hunyuan3D-2 Shape Generator.
Supports single-view (hunyuan3d-dit-v2-0) and multi-view (hunyuan3d-dit-v2-mv).
Weights live in <HUNYUAN_DIR>/weights/tencent/... (downloaded via manage_model.py).
"""

import argparse
import gc
import os
import sys
import time

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
os.environ.setdefault("PYTORCH_ENABLE_MPS_FALLBACK", "1")
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)


def pick_device(requested: str):
    import torch

    if requested != "auto":
        device = requested
    elif torch.cuda.is_available():
        device = "cuda"
    elif hasattr(torch.backends, "mps") and torch.backends.mps.is_available():
        device = "mps"
    else:
        device = "cpu"
    dtype = torch.float16 if device in ("cuda", "mps") else torch.float32
    return device, dtype


def main():
    ap = argparse.ArgumentParser(description="Generate a 3D .glb mesh from image(s) using local Hunyuan3D-2.")
    ap.add_argument("--image", help="Path to single isolated input PNG (single-view mode)")
    ap.add_argument("--front", help="Front view PNG (multi-view mode)")
    ap.add_argument("--left", help="Left view PNG (multi-view mode, optional)")
    ap.add_argument("--back", help="Back view PNG (multi-view mode, optional)")
    ap.add_argument("--right", help="Right view PNG (multi-view mode, optional)")
    ap.add_argument("--output", required=True, help="Output .glb path")
    ap.add_argument("--weights-dir", default=os.path.join(BASE_DIR, "weights"), help="Root weights directory")
    ap.add_argument("--device", default="auto", choices=["auto", "cuda", "mps", "cpu"])
    ap.add_argument("--steps", type=int, default=30)
    ap.add_argument("--guidance", type=float, default=5.5)
    ap.add_argument("--octree", type=int, default=384)
    ap.add_argument("--seed", type=int, default=1234)
    ap.add_argument("--chunks", type=int, default=8000)
    args = ap.parse_args()

    is_multiview = bool(args.front)
    if not is_multiview and not args.image:
        ap.error("Provide --image (single-view) or --front [--left --back --right] (multi-view).")

    import torch
    from PIL import Image
    from hy3dgen.shapegen import Hunyuan3DDiTFlowMatchingPipeline

    t0 = time.time()
    device, dtype = pick_device(args.device)
    print(f"[Hunyuan3D-2] mode={'multiview' if is_multiview else 'single'} device={device} dtype={dtype} steps={args.steps} octree={args.octree}")

    if is_multiview:
        model_root = os.path.join(args.weights_dir, "tencent", "Hunyuan3D-2mv")
        subfolder = "hunyuan3d-dit-v2-mv"
        if not os.path.exists(os.path.join(model_root, subfolder)):
            model_root = "tencent/Hunyuan3D-2mv"
    else:
        model_root = os.path.join(args.weights_dir, "tencent", "Hunyuan3D-2")
        subfolder = "hunyuan3d-dit-v2-0"
        if not os.path.exists(os.path.join(model_root, subfolder)):
            model_root = "tencent/Hunyuan3D-2"

    pipe = Hunyuan3DDiTFlowMatchingPipeline.from_pretrained(
        model_root,
        subfolder=subfolder,
        use_safetensors=True,
        variant="fp16" if dtype == torch.float16 else None,
        device=device,
        dtype=dtype,
    )

    if hasattr(pipe, "vae") and hasattr(pipe.vae, "enable_flashvdm_decoder"):
        pipe.vae.enable_flashvdm_decoder(enabled=True, adaptive_kv_selection=True, topk_mode="mean", mc_algo="mc")
        print(f"[Hunyuan3D-2] Loaded + FlashVDM enabled in {time.time() - t0:.1f}s")
    else:
        print(f"[Hunyuan3D-2] Loaded in {time.time() - t0:.1f}s")

    if is_multiview:
        views = {}
        for k in ("front", "left", "back", "right"):
            p = getattr(args, k)
            if p:
                views[k] = Image.open(p).convert("RGBA")
        image_input = views
    else:
        image_input = Image.open(args.image).convert("RGBA")

    gen = torch.Generator(device="cpu").manual_seed(args.seed)

    t1 = time.time()
    mesh = pipe(
        image=image_input,
        num_inference_steps=args.steps,
        guidance_scale=args.guidance,
        octree_resolution=args.octree,
        num_chunks=args.chunks,
        generator=gen,
    )[0]
    print(f"[Hunyuan3D-2] Generated mesh ({len(mesh.vertices)} verts, {len(mesh.faces)} faces) in {time.time() - t1:.1f}s")

    out_path = os.path.abspath(args.output)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    mesh.export(out_path)
    print(f"[Hunyuan3D-2] Saved: {out_path} ({os.path.getsize(out_path) / 1e6:.2f} MB)")

    # Unload from VRAM / unified memory cleanly before exiting
    del pipe
    gc.collect()
    if device == "cuda":
        torch.cuda.empty_cache()
    elif device == "mps" and hasattr(torch, "mps"):
        torch.mps.empty_cache()


if __name__ == "__main__":
    main()
