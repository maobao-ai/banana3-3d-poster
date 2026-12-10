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
1. **Dynamic Depth-Plane Analysis (No Fixed Layer Count)**:
   Never assume a fixed layer count. Analyze the image's actual spatial depth from farthest to nearest, and split it into however many distinct, visually meaningful depth planes the composition naturally supports so the 3D parallax feels rich and clean.
2. **5-Dimension Selling-Point-Driven Commercial Copy & Layer Plan (Mandatory!)**:
   NEVER drop generic placeholder text or dump every text block onto the same layer. Before authoring `poster_config.json`, extract the product's core commercial selling points and explicitly specify all **5 dimensions** for every text element:
   - **Copy Content (文案内容)**: Derive directly from the product's tangible selling points & material story (e.g., eyewear → `UV400 / 超广角镜框 / 无界视野`; sneakers → `零重力缓震科技 / 踏空而行`; denim headphones → `BEYOND NOISE / PURE SOUND / 丹宁限定 ANC`; fashion editorial → seasonal silhouette & magazine mood). Default to **bilingual Chinese-English (`中英混排`)** unless requested otherwise; ban cheap red discount tags.
   - **Font Pairing (字体选择)**: Match typeface personality to category & selling point using our **50-font curated commercial catalog** in [font-catalog-50.md](./references/font-catalog-50.md) (10 verticals × 5 open-source Google Fonts covering Luxury Magazine Serif, Streetwear Wide, Athletic Condensed, 3C Tech Wide, Apple Minimalist Sans, Beauty/Fragrance, Technical Mono, Retro Slab, Expressive Script, and Chinese Commercial Pairings).
   - **Layout Geometry (排版结构)**: Adapt to the subject's silhouette, negative space, and natural openings (e.g., double-line headline + centered CTA pill framed inside a headphone headband arch; giant word threading through a raised arm/sunglasses arch; balanced bilateral left/right slide-in). Enforce the **20%–35% Golden Occlusion Law** on the back headline.
   - **Visual Styling (视觉样式)**: Sample accents from the image's real highlights and match material finishes (brushed-silver metallic gradients, smoked-chrome vertical fades, frosted glass CTA pills, warm amber glows, crisp contrast shadows).
   - **Context-Driven Z-Layer Assignment (空间层级规划)**:
     - **Explicit Decision Required**: Intentionally assign a Z-depth plane for every text block rather than carelessly dumping all copy onto one layer.
     - **Default Front + Back Preference**: In most commercial posters, placing the giant hero headline behind the subject (`plate-text-back`, `Z < L2`) and key brand/selling-point copy in front (`plate-front`, `Z > L2`, faster foreground parallax) creates the richest 3D dimensionality.
     - **Context-First Override**: Always let the poster's actual **spatial geometry, subject/character relationship, core selling points, and layout composition** make the final call (e.g., tucking an arch CTA behind a headphone headband, inserting copy between midground and foreground framing layers, or keeping an ultra-minimal luxury cover purely single-plane when cleaner).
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
