---
name: banana3-3d-poster
description: >-
  Turn ONE flat portrait, product photo, or editorial artwork into a 60fps
  Vogue-magazine / luxury-ecommerce 3D spatial typography motion poster using
  Nano Banana 3 native RGBA layer decomposition (max 3 concurrent calls) and
  HyperFrames 3D multi-plate rendering. Automatically applies selling-point-driven
  commercial art direction (product selling-point copywriting, category-matched
  font pairing, silhouette-aware layout, material-matched visual styling, explicit
  front/back Z-layer assignment sandwiching the subject between back giant display
  type and front floating ad copy, 20-35% golden occlusion, bilateral left/right
  text entry, 3-tier 3D depth presets, reverse Dolly-Zoom, and true 3D glass-plate
  explosion). Use whenever the user sends an image and asks to make a 3D magazine
  cover, text-behind-subject poster, luxury e-commerce motion ad, or Apple/Vogue
  spatial typography video.
---

# Banana 3 → 3D Spatial Typography Poster Skill (`banana3-3d-poster`)

Turn ONE flat photo or product shot into a **60fps Vogue / Gentle Monster / Nike-grade 3D spatial typography motion poster** with zero AI redrawing, zero face/product drift, and true 3D multi-plate depth.

Every run gets an isolated timestamped workspace (`YYYYMMDD_HHMMSS`), saves all Nano Banana 3 prompts (`prompts.md` + `prompts.json`), enforces rate-limit-safe concurrency (**max 3 concurrent calls**), verifies native RGBA alpha channels, and renders a visually QA-checked 60fps MP4.

## Directory Convention

Default task root (override with `--base-dir` if specified):
`./3d-poster-tasks/YYYYMMDD_HHMMSS/`

```text
YYYYMMDD_HHMMSS/
├── original_raw.<ext>        # Exact user-supplied source image
├── original_clean.png        # Border-cropped clean artwork
├── prompts.md                # Saved depth analysis + One-Shot & Per-Layer English prompts
├── prompts.json              # Machine-readable prompt manifest
├── poster_config.json        # Art direction, bilingual copy, 3D depth preset & layer config
├── layers/                   # L1.jpg (inpainted bg), L2.png (RGBA hero), optional L3.png (fg)
├── video-demo/               # Generated HyperFrames 60fps 3D multi-plate project
├── qa/                       # qa_layers_composite.png & qa_video_keyframes.png
└── output/                   # poster_3d_60fps.mp4
```

## Workflow

*(Below, `<SKILL_DIR>` refers to the folder containing this `SKILL.md`.)*

### Step 1 — Initialize Workspace & Inspect Image
Run [init_poster_task.py](./scripts/init_poster_task.py):

```bash
python "<SKILL_DIR>/scripts/init_poster_task.py" --image "<path-to-image>" --base-dir "./3d-poster-tasks"
```

Visually inspect the source image to understand its category (fashion editorial, eyewear, sneakers, hardware, cinema/illustration), natural highlight colors, and clean negative-space zones.

### Step 2 — Commercial Art Direction & Layer Plan (Mandatory!)
Read [art-direction-and-typography.md](./references/art-direction-and-typography.md) and plan:
1. **Dynamic Scene-Agnostic Layer Count Analysis (NEVER Hardcode 2 Layers!)**:
   Inspect the entire scene from **far → near** instead of relying on fixed presets:
   - **Find Natural Depth Discontinuities**: Even after isolating the hero subject, check whether the surrounding environment itself has clean depth breaks **behind** the hero (e.g. distant sky/backdrop/bokeh vs. midground architecture/ground/furniture/props) OR **in front of** the hero (detached foreground framing elements). Split into **2–4+ layers** based on the scene's actual visual depth planes rather than lazily collapsing the entire background into 1 flat layer.
2. **5-Dimension Selling-Point-Driven Commercial Copy & Layer Plan (Mandatory!)**:
   NEVER drop generic placeholder text or dump every text block onto the same layer. Before authoring `poster_config.json`, extract the product's core commercial selling points and explicitly specify all **5 dimensions** for every text element:
   - **Copy Content (文案内容)**: Derive directly from the product's tangible selling points & material story (e.g., eyewear → `UV400 / 超广角镜框 / 无界视野`; sneakers → `零重力缓震科技 / 踏空而行`; denim headphones → `BEYOND NOISE / PURE SOUND / 丹宁限定 ANC`; fashion editorial → seasonal silhouette & magazine mood). Default to **bilingual Chinese-English (`中英混排`)** unless requested otherwise; ban cheap red discount tags.
   - **Font Pairing (字体选择)**: Match typeface personality to category & selling point (`Playfair Display` + `Noto Serif SC` for luxury magazines; `Syne` / `Space Grotesk` + `Noto Sans SC` for eyewear/streetwear; `Oswald` / `Space Grotesk` + `JetBrains Mono` for sneakers/sports; `Orbitron` wide geometric tech + `Noto Sans SC` for 3C audio/hardware).
   - **Layout Geometry (排版结构)**: Adapt to the subject's silhouette, negative space, and natural openings (e.g., double-line headline + centered CTA pill framed inside a headphone headband arch; giant word threading through a raised arm/sunglasses arch; balanced bilateral left/right slide-in). Enforce the **20%–35% Golden Occlusion Law** on the back headline.
   - **Visual Styling (视觉样式)**: Sample accents from the image's real highlights and match material finishes (brushed-silver metallic gradients, smoked-chrome vertical fades, frosted glass CTA pills, warm amber glows, crisp contrast shadows).
   - **Explicit Z-Layer Assignment (所属空间层级 — Front + Back Sandwich!)**: NEVER put all text behind the subject! Explicitly assign every copy block to either:
     - **Back Typography Layer (`plate-text-back`, `Z < L2`)**: ONLY the giant hero display word(s) (plus optional hollow-arch CTA) meant to sit **behind** the subject with 20%–35% occlusion and receive real-time dynamic cast shadows.
     - **Front Foreground Layer (`plate-front`, `Z > L2`, physically IN FRONT of the subject!)**: Brand wordmarks, top spec/edition badges, mid selling-point callouts, SKU/model nameplates, and bottom Chinese hero slogans — moving with **faster foreground parallax than `L2`** so the subject is truly sandwiched *between* back and front typography!
3. **Save `prompts.md`, `prompts.json`, and the 5-dimension copy/layer spec inside `task_dir` BEFORE calling `image-generator`.**

### Step 3 — Rate-Limited Native RGBA Extraction (Max 3 Concurrent)
**STRICT CONCURRENCY CAP — MAX 3 CONCURRENT CALLS:**
- **NEVER launch more than 3 `invoke_subagent` (`TypeName: "image-generator"`) calls simultaneously.** If >3 layers exist, wait for Batch 1 (up to 3) to finish completely before starting Batch 2.
- **CRITICAL RULE — NEVER mention green screen (`#00FF00`) or solid-color fallback!** Request strictly:
  `Output a PNG with a 100% true transparent alpha background (RGBA PNG, no solid color fill, no white background, no black background, no checkerboard pattern).`
- Enforce pixel-locked alignment and exact `aspect_ratio` from Step 1.
- **Fail-Fast on 429 / 503**: If any call returns `HTTP 429 RESOURCE_EXHAUSTED` or `HTTP 503 UNAVAILABLE`, stop immediately without retry loops, save completed layers, and point the user to `<task_dir>/prompts.md` and `<task_dir>/layers/`.

### Step 4 — Verify Alpha Channels & Composite QA
Copy layers into `<task_dir>/layers/` (`L1.jpg`/`L1.png`, `L2.png`, optional `L3.png`) and run [verify_poster_layers.py](./scripts/verify_poster_layers.py):

```bash
python "<SKILL_DIR>/scripts/verify_poster_layers.py" --task-dir "<task_dir>"
```

Visually inspect `<task_dir>/qa/qa_layers_composite.png` to confirm `L2+` have genuine RGBA transparency (`alpha_zero_pct > 5%`), zero halos, and pixel-locked alignment against `original_clean.png`.

### Step 5 — Author `poster_config.json`, Build & Render 60fps 3D Poster
Write `<task_dir>/poster_config.json` with:
- **`depth_intensity`**: `"low"` / `"medium"` / `"high"` (**DEFAULT: `"high"`**):
  - `low`: gentle editorial parallax (`±24px`), `-16°` tilt, `±48px` Z-split.
  - `medium`: balanced commercial depth (`±38px`), `-24°` tilt, `±78px` Z-split.
  - `high` *(default)*: dramatic 2.2× parallax (`±52px`), **Reverse Dolly-Zoom** (`L1: 1.28→1.20`, `L2: 1.14→1.26`), deep dynamic cast shadow (`±28px`), optical `L1` blur (`1.5px`), bilateral left/right text entry, and **-32° true 3D multi-plate Z-explosion (`±105px`)**!
- `font_style` (`"editorial"` or `"industrial"`), `accent_color`, `levitate_l2` (`true` for isolated floating products), `headline` (`left`, `right`, `top_px`, `font_size`), `blocks`, and `callouts`.

Run [build_poster_project.py](./scripts/build_poster_project.py) and render with HyperFrames:

```bash
python "<SKILL_DIR>/scripts/build_poster_project.py" --config "<task_dir>/poster_config.json"
cd "<task_dir>/video-demo" && npx hyperframes render --output "../output/poster_3d_60fps.mp4"
```

### Step 6 — Visual Keyframe Inspection & Delivery
Run [qa_video_strip.py](./scripts/qa_video_strip.py) to extract 6 keyframes (`0.6s`, `1.4s`, `2.6s`, `4.2s`, `6.8s`, `10.5s`):

```bash
python "<SKILL_DIR>/scripts/qa_video_strip.py" \
  --video "<task_dir>/output/poster_3d_60fps.mp4" \
  --output "<task_dir>/qa/qa_video_keyframes.png"
```

Visually inspect `qa_video_keyframes.png` to confirm:
1. Bilateral text entry slides cleanly from both edges without clipping;
2. The hero headline obeys the **20%–35% golden occlusion law** (100% readable!);
3. Zero black edges during maximum `high`-intensity parallax swing;
4. True 3D glass-plate Z-separation renders cleanly at `t = 6.8s`.

Deliver clickable links to `output/poster_3d_60fps.mp4`, `prompts.md`, and both QA sheets.
