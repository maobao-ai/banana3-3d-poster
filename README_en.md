# banana3-3d-poster

[简体中文](README.md) | **English**

> **Turn ONE flat portrait or product photo into a 60fps Vogue-magazine / luxury e-commerce 3D spatial typography motion poster — native RGBA layers, bilateral kinetic text, real 3D multi-plate depth, zero AI morphing.**

> 🔥 **Sister Skill**: Looking for pure 60fps 2.5D parallax reels for illustrations & landscapes? Check out [banana3-25d-parallax](https://github.com/maobao-ai/banana3-25d-parallax).

![3-Category 3D Spatial Typography Motion Poster Showcase](assets/showcase_trio.png)

![Native RGBA Decomposition & 4-Plane Sneaker Composite QA](assets/showcase_layers.png)

---

## Features

* **Rate-Limited Native RGBA Decomposition (Max 3 Concurrent)**: Calls Antigravity's built-in `Nano Banana 3` (`image-generator`) in safe batches capped at **3 concurrent calls** — outputting true 4-channel transparent PNGs (crisp sunlit hair, sunglasses rims, levitating sneakers) with seamless background inpainting and zero green-screen keying.
* **Built-In Commercial Art Direction Engine**:
  * **Category-Matched Typography**: High-fashion editorial (`Playfair Display` + `Noto Sans SC`), eyewear & sneakers (`Oswald` + `JetBrains Mono` + `Noto Sans SC`).
  * **Highlight Palette Sampling**: Samples accent hues directly from the photo's natural light highlights.
  * **20%–35% Golden Occlusion Law**: Positions giant headlines behind hair/sunglasses/collars with 20%–35% overlap — unmistakable 3D depth while remaining 100% readable.
  * **Bilateral Left/Right Kinetic Entry**: Split mastheads converge from both edges behind the subject while editorial blocks, vertical magazine barcodes, and hero slogans glide in cleanly from both sides.
* **3-Tier 3D Depth Intensity (`low` / `medium` / `high` — Default: `high`)**: Default `high` mode unlocks **2.2× parallax swing, Reverse Dolly-Zoom, dynamic subject-to-text cast shadows, optical background blur, and a 32° true 3D multi-plate glass explosion**.
* **Prompt Archiving & Isolated Workspaces**: Auto-creates `YYYYMMDD_HHMMSS` folders with saved `prompts.md` / `prompts.json` for effortless manual web fallback if servers hit peak capacity.

---

## Requirements

1. **Agent Environment**: [Google Antigravity](https://antigravity.google/) (with built-in `Nano Banana 3`)
2. **Python 3.10+** & dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   *(Packages: `pillow`, `numpy`)*
3. **Node.js 18+ & HyperFrames** (for 60fps vector-typography 3D video rendering)
4. **FFmpeg** on system `PATH`

---

## Installation

### Option 1: Global Install in Antigravity (Recommended)

**Windows (PowerShell):**
```powershell
git clone https://github.com/maobao-ai/banana3-3d-poster.git "$env:USERPROFILE\.gemini\config\skills\banana3-3d-poster"
pip install -r "$env:USERPROFILE\.gemini\config\skills\banana3-3d-poster\requirements.txt"
```

**macOS / Linux:**
```bash
git clone https://github.com/maobao-ai/banana3-3d-poster.git ~/.gemini/config/skills/banana3-3d-poster
pip install -r ~/.gemini/config/skills/banana3-3d-poster/requirements.txt
```

### Option 2: Workspace-Local Install
```bash
git clone https://github.com/maobao-ai/banana3-3d-poster.git .agents/skills/banana3-3d-poster
```

---

## Usage

Drop any portrait or product photo into Antigravity and send one prompt:

```text
Use banana3-3d-poster to turn this photo into a Vogue-style 3D motion magazine cover
```

Or for e-commerce products:

```text
Use banana3-3d-poster to create a high-3D eyewear commercial poster for these sunglasses
```

---

## Author

* X (Twitter): [@maobao_ai](https://x.com/maobao_ai)
* Sister Skill: [banana3-25d-parallax](https://github.com/maobao-ai/banana3-25d-parallax)
* License: [MIT](LICENSE)
