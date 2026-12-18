---
name: blender-pbr-physics-realism
description: Deep Physically Based Rendering (PBR) physics, Principled BSDF v2 / OpenPBR architecture, Blender 5.3 Cycles & EEVEE raytracing parity, CC0 texture sourcing (Poly Haven, ambientCG), and zero-hallucination image-to-PBR lookdev workflow. Use whenever creating photorealistic materials, matching a reference photograph, diagnosing flat/plastic/unrealistic shading, or verifying lighting consistency across Cycles and EEVEE in Blender 5.x.
license: MIT
metadata:
  author: local-deep-research
  version: "1.0.0"
  blender-target: "5.3"
  triggers: PBR, energy conservation, Fresnel, IOR, roughness, Principled BSDF, photorealistic, reference photo, EEVEE raytracing, Cycles, Poly Haven, ambientCG, OpenPBR, dispersion, thin wall, thin film
---

# Blender 5.3 PBR Physics & Photorealism Mastery

Materials look photorealistic across *every* lighting setup only when they obey the physics of light–surface interaction. Never guess magic numbers or fake lighting in base color.

## 1. The Four Laws of Physically Based Rendering

### Law 1 — Energy Conservation
A passive surface can **never reflect more light than it receives**:
- **Reflected Specular + Refracted/Diffuse + Absorbed = 1.0**
- As **Roughness** increases, the specular highlight becomes **wider AND dimmer** (same total energy spread over a larger solid angle). Blender's Principled BSDF uses **Multiscatter GGX**, preserving energy at high roughness instead of darkening edges.
- **Dielectrics (Metallic = 0.0)**: Light that does not reflect at the air–surface boundary enters the material, scatters inside (diffuse / subsurface / transmission), and exits tinted by `Base Color`. Specular reflections are **achromatic (white)** — tinted only by the light source, never by `Base Color`.
- **Conductors / Metals (Metallic = 1.0)**: Free electrons absorb almost all refracted light immediately (zero diffuse component). All reflected light is specular and **tinted by `Base Color`** (which encodes F0 reflectance).
- **Binary Metallic Rule**: Keep `Metallic` strictly `0.0` (dielectric) or `1.0` (bare metal). Intermediate values (`0.2–0.8`) violate energy conservation except on thin transition masks (e.g., dust/paint chipping edges between bare metal and dielectric coating).

### Law 2 — Fresnel Reflection & IOR
**Every surface becomes a near-perfect mirror at grazing angles (90° from surface normal)**, even matte rubber, rough concrete, or raw wood (Schlick's approximation):
```
F(θ) = F0 + (1 - F0) * (1 - cos θ)^5
F0   = ((IOR - 1) / (IOR + 1))^2
```
- **Dielectrics** have low head-on reflectance `F0` (typically `0.02–0.08`, i.e., 2%–8%):
  - Water: `IOR = 1.333` → `F0 = 2.0%`
  - Ice: `IOR = 1.31` → `F0 = 1.8%`
  - Plastic / Acrylic / PMMA: `IOR = 1.46–1.49` → `F0 ≈ 3.5%–3.9%`
  - Glass / Wood / Stone / Paint / Skin: `IOR = 1.45–1.55` → `F0 ≈ 4.0%`
  - Gemstone / Sapphire: `IOR = 1.77` → `F0 = 7.7%`
  - Diamond: `IOR = 2.418` → `F0 = 17.2%`
- **Blender Principled BSDF `IOR` vs `Specular IOR Level`**:
  - Leave `Specular IOR Level = 0.5` (default) and set physical **`IOR`** directly! At `Specular IOR Level = 0.5` and `IOR = 1.5`, Blender produces the physical 4% dielectric reflectance.
  - Only lower `Specular IOR Level` (`0.15–0.35`) for micro-occluded cavities (e.g., deep cloth weave, porous charcoal) where micro-shadowing traps grazing light.
- **Conductors (Metals)** have high `F0` (`50%–98%`), encoded directly in `Base Color` (linear RGB, NOT sRGB):
  - Silver `(0.972, 0.960, 0.915)` | Aluminum `(0.913, 0.922, 0.924)` | Gold `(1.000, 0.766, 0.336)`
  - Copper `(0.955, 0.638, 0.538)` | Brass `(0.910, 0.778, 0.423)` | Iron/Steel `(0.560, 0.570, 0.580)`
  - Chrome `(0.550, 0.556, 0.554)` | Titanium `(0.542, 0.497, 0.449)`

### Law 3 — Microfacet Roughness & Surface Breakup
- Roughness describes microscopic surface normal variance (microfacets): `0.0` = optical mirror, `1.0` = fully diffuse.
- **Real surfaces are NEVER uniform**: Uniform roughness is the #1 cause of "CGI plastic" renders. Always break up roughness with:
  1. A scanned CC0 Roughness map (`Non-Color`), OR
  2. Multi-frequency procedural breakup (broad macro smudges/fingerprints + fine micro grain) mapped into a physically valid narrow band via `ShaderNodeMapRange` (e.g., polished wood `0.18–0.32`, worn concrete `0.78–0.94`, brushed steel `0.22–0.38`).
- **Avoid `Roughness = 0.0`** on opaque surfaces (produces sterile mathematical mirrors); use `0.02–0.06` minimum for polished chrome/lacquer.
- **Diffuse Roughness** (Blender 4.3+/5.x Oren-Nayar): Set `Diffuse Roughness = 0.4–0.8` on chalky, dusty, clay, plaster, or raw concrete surfaces so grazing diffuse light flattens realistically instead of looking Lambertian/plastic.

### Law 4 — Albedo Calibration & Color Spaces
- **Albedo = pure diffuse reflectance with ZERO baked lighting, shadows, or ambient occlusion.**
- **Dielectric sRGB bounds**: Real-world charcoal/rubber never drops below ~`sRGB 35–50` (`linear 0.017–0.032`); fresh snow/chalk never exceeds ~`sRGB 235–243` (`linear 0.83–0.90`). Pure black `(0,0,0)` kills bounce light; pure white `(1,1,1)` causes fireflies and blows out highlights.
- **Metal sRGB bounds**: Bare metals stay bright (`sRGB 180–255`, `linear ≥ 0.45`). Dark "black metal" in real life is either anodized/painted dielectric coating (`Metallic = 0`) or oxidized/oiled metal (`Roughness 0.4–0.65`, dark linear albedo with dielectric coat).
- **Mandatory Image Color Spaces**:
  - `Base Color`, `Emission Color`, `Coat Tint`, `Sheen Tint` → **`sRGB`** (or Linear for EXR)
  - `Roughness`, `Metallic`, `Normal`, `Bump/Height`, `Displacement`, `AO`, `Alpha/Opacity`, `ORM` → **`Non-Color`** (NEVER sRGB! sRGB gamma-curves roughness and tilts normal vectors!)
- **Normal Map Convention**: Blender uses **OpenGL (+Y green)**. If importing DirectX (`-Y`) maps (e.g., Unreal/Substance DX exports), invert the Green channel (`Separate Color → Math(Subtract 1.0 - G) → Combine Color`) before `ShaderNodeNormalMap`.

---

## 2. Blender 5.3 Principled BSDF v2 (OpenPBR-Aligned Layer Stack)

Principled BSDF stacks physical layers from bottom to top:
`Base (Metal / Diffuse / SSS / Transmission) → Specular (IOR) → Thin Film → Coat → Sheen → Emission`

All 34 live-verified Blender 5.3.0 inputs:
- **Core**: `Base Color`, `Metallic`, `Roughness`, `IOR`, `Alpha`, `Thin Wall` (bool, 5.2+ for single-plane window glass/leaves/paper!), `Normal`, `Weight`
- **Diffuse**: `Diffuse Roughness` (Oren-Nayar micro-roughness for plaster/clay/concrete)
- **Subsurface**: `Subsurface Weight`, `Subsurface Radius`, `Subsurface Scale` (in meters! Human skin ≈ `0.005–0.015m`), `Subsurface IOR` (use `set_input` helper — `enabled=False` in 5.x!), `Subsurface Anisotropy`
- **Specular**: `Specular IOR Level`, `Specular Tint`, `Anisotropic`, `Anisotropic Rotation`, `Tangent`
- **Transmission & Dispersion (5.3!)**: `Transmission Weight`, `Transmission Dispersion Scale`, `Transmission Dispersion Abbe Number` (default 20; diamond ≈ `44`, crown glass ≈ `58`, flint glass ≈ `30`)
- **Coat (lacquer, car paint, wet surfaces, varnished wood)**: `Coat Weight`, `Coat Roughness`, `Coat IOR` (1.5 lacquer, 1.33 water film), `Coat Tint`, `Coat Normal`
- **Sheen (microfiber, velvet, cotton, peach fuzz, dust)**: `Sheen Weight`, `Sheen Roughness`, `Sheen Tint`
- **Emission**: `Emission Color`, `Emission Strength`
- **Thin Film (soap bubbles, oil slicks, anti-reflective lens coatings, heat-tinted titanium)**: `Thin Film Thickness` (nm, e.g. `250–650`), `Thin Film IOR` (e.g. `1.33` soap/water, `1.5` oil)

### Blender 5.3 `bpy` Safety Rules
- Do **not** rely on `mat.use_nodes = True` (deprecated in 5.0, slated for removal in 6.0); newly created materials already have a node tree with `Principled BSDF` and `Material Output`.
- Use `ShaderNodeMix` with `data_type = 'RGBA'` (modern replacement for `ShaderNodeMixRGB`).
- Always use a safe socket setter because `Subsurface IOR` and `Weight` have `enabled=False` in Blender 5.x:
```python
def set_input(node, name, value):
    for inp in node.inputs:
        if inp.name == name:
            inp.default_value = value
            return True
    raise KeyError(f"Socket '{name}' not found on {node.name}")
```

---

## 3. Render Engines: Cycles vs EEVEE (Blender 5.3) Parity

Make materials look consistent across lighting setups by calibrating color management and engine settings first:

### Color Management (Mandatory for Photorealism)
- **View Transform**: `AgX` (cinematic filmic highlight roll-off) or `Khronos PBR Neutral` (exact albedo fidelity for product/reference matching). **Never** use `Standard` for photoreal renders.
- **Look**: `None` or `AgX - Punchy` / `AgX - Medium High Contrast`.
- **Exposure**: Adjust exposure here instead of overdriving light watts or clipping albedo.

### Cycles (Path Tracer — Ground Truth Photorealism)
- Hardware: `scene.cycles.device = 'GPU'` (Apple M5 **METAL** already enabled in Preferences).
- Samples: `64–128` lookdev preview, `256–512` production (`use_adaptive_sampling = True`, `adaptive_threshold = 0.01`, `use_denoising = True`, `denoiser = 'OPENIMAGEDENOISE'`).
- Bounces: `max_bounces = 12`, `diffuse_bounces = 4`, `glossy_bounces = 4`, `transmission_bounces = 16–24` (prevents black glass!), `transparent_max_bounces = 8–16` (for foliage/alpha).
- Displacement: For real silhouette relief (brick, stone, bark, terrain), set `mat.displacement_method = 'BOTH'` (or `'DISPLACEMENT'`) with a `ShaderNodeDisplacement` (`Midlevel = 0.5`, physical `Scale` in meters) + Subsurf/Adaptive Subdivision.

### EEVEE (Real-Time PBR in Blender 5.3)
- Engine identifier in Blender 5.x is **`'BLENDER_EEVEE'`** (NOT `'BLENDER_EEVEE_NEXT'`).
- Turn on **Raytracing** for physically accurate reflections, refractions, and diffuse bounce:
  ```python
  scene.render.engine = 'BLENDER_EEVEE'
  scene.eevee.use_raytracing = True
  scene.eevee.ray_tracing_method = 'SCREEN'
  scene.eevee.ray_tracing_options.resolution_scale = '2'   # '1' for final crisp reflections
  scene.eevee.ray_tracing_options.use_denoise = True
  scene.eevee.use_fast_gi = True
  scene.eevee.fast_gi_method = 'GLOBAL_ILLUMINATION'
  scene.eevee.taa_render_samples = 64
  ```
- Place a **Light Probe → Sphere (Cubemap)** / **Plane (Reflection Plane)** for glossy interiors so off-screen reflections stay physically consistent with Cycles.
- Note: Native `Transmission Dispersion` and true multi-bounce caustics require **Cycles**.

---

## 4. Real PBR Texture Sourcing Hierarchy (Zero Hallucination)

Never paint flat solid colors when real-world PBR texture maps are available:
1. **Poly Haven (100% Free CC0 — HDRIs, Photoscanned PBR Materials, Models)**:
   - Via `mcp-for-blender`: call `search_assets(source="polyhaven", query=..., asset_type="textures"|"hdris"|"models")` → `import_asset(...)`!
   - Via Blender 5.3 Asset Browser: **Poly Haven Lite** remote asset library (installed & enabled).
2. **ambientCG (100% Free CC0 — 2,000+ PBR Materials & HDRIs)**:
   - Via Blender 5.3 Asset Browser: **ambientCG Lite** remote asset library OR **AmbientCG Material Importer** addon (installed & enabled).
3. **Local / Custom PBR Map Folders**:
   - Use **Node Wrangler** (`Ctrl+Shift+T`) or `blender-pbr-materials` (`build_pbr_material`) to auto-wire Color (`sRGB`), Roughness/Metallic/Normal/Displacement (`Non-Color`) with `Mapping` + `Texture Coordinate` (`UV` or `Object` Box Projection).
4. **Procedural + Layered Lookdev**:
   - Build multi-scale Principled BSDF graphs, or layer edge wear / grime / dust using `smart_material` (`blender-pbr-materials`) or **LookDeck** (`pbr_lookdev` extension).
   - Bake procedural PBR to image maps (`bake_maps` or **The Better Baker**) when exporting to Unreal/Unity/Godot/glTF.

---

## 5. Zero-Hallucination Image-to-PBR Protocol

When the user provides a reference photo/image and asks to recreate it realistically in Blender:
1. **Physical Deconstruction (Before Any Code)**:
   - Identify **real-world scale** (meters), primary silhouette proportions, and camera focal length/angle.
   - Break every visible surface into a material spec table: `Dielectric vs Metal`, `sRGB Albedo range`, `Roughness range + breakup pattern`, `IOR / Coat / Sheen / SSS / Transmission`, `Macro vs Micro bump/displacement`.
   - Identify **lighting**: key light direction, softness (area size / sun angle), color temperature (Kelvin), sky/HDRI environment, and shadow contrast ratio.
2. **Neutral HDRI Lookdev Check**:
   - Test every material under a neutral Poly Haven studio/outdoor HDRI FIRST (energy conservation & Fresnel check — metals must read as metal, dielectrics must not glow or clip).
3. **Target Lighting & Camera Match**:
   - Match the reference image's camera lens, elevation, and lighting mood.
4. **Visual Verification Loop (Mandatory — Never Claim Done Blindly)**:
   - Capture views via `mcp-for-blender` (`look` / `viewport_capture`) OR render via Cycles (`review_shots` / `bpy.ops.render.render`).
   - Compare the rendered image directly against the user's reference image: check silhouette, proportions, roughness highlight width, Fresnel rim, albedo value, and shadows.
   - Fix every discrepancy iteratively until the render genuinely matches the photo.
