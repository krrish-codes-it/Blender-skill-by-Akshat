# Local Image-to-3D Model: Tencent Hunyuan3D-2

Model weights (~5–9.6 GB FP16) are **not committed** to this Git repo. Use `manage_model.py` so your AI agent (or you) can download, run, and unload weights cleanly on demand.

## Model Links
- **Official Repository:** https://github.com/Tencent-Hunyuan/Hunyuan3D-2
- **Single-View + VAE Weights (~5.0 GB):** https://huggingface.co/tencent/Hunyuan3D-2 (`hunyuan3d-dit-v2-0`, `hunyuan3d-vae-v2-0`)
- **Multi-View Weights (~4.6 GB):** https://huggingface.co/tencent/Hunyuan3D-2mv (`hunyuan3d-dit-v2-mv`)

## Commands (AI-Agent Ready)

```bash
# 1. Check current install & weights status
python3 ai-models/hunyuan3d-2/manage_model.py status

# 2. Setup runtime + download single-view FP16 weights (~5 GB)
python3 ai-models/hunyuan3d-2/manage_model.py download --variant single
# (Use --variant mv for multi-view, or --variant all for both)

# 3. Generate a .glb 3D mesh from an isolated PNG (auto CUDA / Apple Silicon MPS / CPU + FlashVDM)
~/.local/share/hunyuan3d-2/.venv/bin/python ~/.local/share/hunyuan3d-2/generate_3d.py \
  --image input.png \
  --output output.glb

# 4. Unload weights to reclaim disk space (keeps venv ready)
python3 ai-models/hunyuan3d-2/manage_model.py unload

# 5. Full uninstall (removes weights + venv + cloned repo)
python3 ai-models/hunyuan3d-2/manage_model.py unload --all
```
