# Image Prompting Craft & Visual Parameter Engine

This guide encodes deterministic visual prompt engineering techniques across **Midjourney, Flux, DALL-E 3, and Adobe Photoshop Firefly**.

---

## 1. The 6-Layer Photographic Prompt Formula

To produce photorealistic, high-impact imagery instead of generic AI-looking visuals, structure every visual prompt using these 6 layers:

```
[Subject & Core Action] + [Camera & Lens Optics] + [Lighting & Atmospheric Dynamic] + [Environment & Composition] + [Film Stock / Render Engine] + [Platform Parameters]
```

### Layer 1: Subject & Pose
- Specify exact subject attire, posture, and facial expression. Avoid vague descriptors like "beautiful" or "cool".
- *Example:* "A 35-year-old female software architect in minimalist navy tailoring, inspecting a holographic code graph with focused intensity."

### Layer 2: Camera & Lens Optics
- **85mm f/1.4:** High-end portraiture, creamy bokeh, sharp subject isolation.
- **35mm f/2.0:** Environmental portrait, natural documentary perspective.
- **24mm f/2.8:** Architectural breadth, dynamic expansive framing.
- **100mm f/2.8 Macro:** Extreme texture detail (watch mechanisms, skin texture, fabric weaves).
- **Camera Rig:** Hasselblad H6D-100c medium format, Leica M11, or 35mm film camera.

### Layer 3: Lighting & Atmospherics
- **Volumetric Lighting / God Rays:** Sunbeams cutting through haze or glass.
- **Rembrandt Lighting:** 45-degree studio key light casting a distinct triangle of light on the shadowed cheek.
- **Cinematic Chiaroscuro:** Deep contrast between dramatic highlights and dark shadows.
- **Golden Hour Rim Light:** Warm backlight separating the subject from the background.
- **Cyberpunk Neon Underglow:** High-saturation cyan and magenta split-lighting.

### Layer 4: Composition & Negative Space
- **Negative Space for Copy:** "Generous negative space on the left third with soft neutral background, designed for headline typography overlay."
- **Rule of Thirds / Dynamic Diagonals:** Creating leading lines into the focal subject.
- **Low-Angle Hero Shot:** Camera positioned slightly below eye level to project authority.

### Layer 5: Film Stock & Render Engine
- **Film Realism:** "Shot on Kodak Portra 400, authentic subtle 35mm grain, organic color gradation, slight halation."
- **3D Render / Product CAD:** "Octane Render, Unreal Engine 5.4, photorealistic raytraced reflections, subsurface scattering, 8K resolution."

---

## 2. Platform-Specific Parameter Engines

### A. Midjourney (v6.1) Syntax
- **Aspect Ratio:** `--ar 16:9` (Landscape/YouTube/Web), `--ar 4:5` (Instagram Feed), `--ar 9:16` (Stories/Reels/TikTok), `--ar 1:1` (Square).
- **Stylize (`--s <0-1000>`):** Low (`--s 50`) for strict prompt accuracy; High (`--s 750`) for artistic embellishment. Default: `--s 250`.
- **Chaos (`--c <0-100>`):** Varied concept exploration. Use `--c 10-20` for ideation.
- **Negative Prompting (`--no`):** `--no text, watermark, blur, logo, extra limbs, plastic skin, oversaturation, cartoon`.

### B. Flux (Black Forest Labs)
- Flux excels at text rendering and photorealism.
- Put desired text in quotes: `"A minimalist coffee bag with the text 'APEX COFFEE' rendered cleanly in bold sans-serif typography."`
- Use natural descriptive language rather than comma-separated tag lists.

### C. Adobe Photoshop Firefly (Generative Fill)
- Describe the integration and interaction with existing canvas elements:
- *"Extend the wooden table surface to the right edge with matching grain, seamless shadow continuation, and natural studio falloff."*
