# Commercial Art Direction, Typography & 3D Depth Reference

## 1. The 4-Step Commercial Art Direction Framework

Before writing a single line of HTML/CSS for a 3D spatial poster, evaluate the image across these 4 pillars:

### Pillar A — Category → Font Family Pairing
| Category | Primary Back Display Font | Secondary / Spec Font | Chinese Pairing | Reference Feel |
| :--- | :--- | :--- | :--- | :--- |
| **High-Fashion Magazine** (Editorial Portrait / Architecture) | `Playfair Display` (700/900 Didone serif) | `Montserrat` (500/700) | `Noto Sans SC` (800/900) | *VOGUE* / *Harper's Bazaar* |
| **Eyewear / Tech / Y2K Streetwear** | `Oswald` (700 condensed bold) | `JetBrains Mono` (700) | `Noto Sans SC` (800/900) | *Gentle Monster* / *Oakley* / *Apple* |
| **Sneakers / Sports / Industrial Hardware** | `Oswald` (700 heavy) | `JetBrains Mono` (700) + `Montserrat` | `Noto Sans SC` (800/900) | *Nike SNKRS* / *Off-White* |
| **Eastern Cinema / Fantasy / Wuxia** | `Playfair Display` or `Noto Serif SC` | `Montserrat` | `Noto Serif SC` / `Noto Sans SC` | *Ghost of Tsushima* / Film Posters |

### Pillar B — Color Sampling from Artwork Highlights
- **NEVER invent random clashing neon colors!**
- Extract the accent color directly from the image's natural light highlights:
  - Warm autumn sunlight / caramel fabric → Champagne Gold (`#fde8c4`)
  - Clear sky / metallic silver chrome → Glacial Sky Blue (`#7dd3fc`) + Liquid Silver gradient
  - Molten amber studio rim light / canyon rocks → Fiery Amber (`#fb923c` / `#fed7aa`)
  - Purple moonlight / twilight flora → Soft Lavender (`#d8b4fe`)

### Pillar C — The 20%–35% Golden Occlusion Law
- **CRITICAL**: The giant display headline sandwiched behind the hero (`L2`) MUST remain **instantly readable within 0.2 seconds**!
- Position the hero word vertically so the subject's hair crown, hat brim, sunglasses rim, or sneaker collar overlaps **ONLY 20%–35%** of the letters.
- **NEVER** stack a second big back-layer word behind a wide torso/shoe body where 70%+ gets blocked into illegible ghost fragments.
- Place high-information density elements (**vertical magazine barcode, SKU/model nameplate, 4-char Chinese hero slogan**) on the **Front Print Layer (`plate-front`)** over the darkest/calmest bottom corner with a subtle bottom scrim.

### Pillar D — Anti-Cheap-Promo Copy Architecture
- **BANNED**: Red discount stickers, "限时抢购", "爆款推荐", "9.9包邮", cluttered walls of text.
- **STANDARD LUXURY COVER GRID**:
  1. **Giant Back Hero Word** (split left half + right half, gliding in bilaterally from both edges to lock behind the subject!)
  2. **2 Clean Mid/Upper Spec or Mood Blocks** (left-aligned on left edge, right-aligned on right edge — sliding in from their respective edges)
  3. **Bottom-Left Vertical Barcode + Model/Issue Nameplate** (slides in from left)
  4. **Bottom-Right Hero Slogan** (4-character Chinese impact headline + tracked English subline — slides in from right)
- **Language Modes**: Default to **Bilingual Chinese-English (`中英混排`)** for Chinese social/e-commerce audiences; switch cleanly to pure English or pure Chinese if the user asks.

---

## 2. True 3D Multi-Plate Architecture (Preventing CSS Flattening!)

To achieve **real 3D multi-plate physical separation** during the 32° side inspection:
- Place `perspective(1400px) rotateX(...) rotateY(...)` + `transform-style: preserve-3d` directly on `.poster-rig`.
- **NEVER** wrap all layers inside a single `overflow: hidden` parent! Instead, make each depth plane its own sibling `.plate` (`width: W; height: H; overflow: hidden; border-radius: 20px;`) directly under `.poster-rig`:
  - `plate-l1`: `L1` clean background + atmospheric glow (`translateZ(-explodeZ * 0.92 * ex)`)
  - `plate-text-back`: Giant sandwiched headline + dynamic `L2` cast shadow (`translateZ(1px)`)
  - `plate-l2`: Native RGBA hero cutout (`translateZ(2 + explodeZ * 0.96 * ex)`)
  - `plate-l3` *(optional)*: Extreme foreground framing objects like boulders/foliage (`translateZ(3 + explodeZ * 1.05 * ex)`)
  - `plate-front`: Front print typography + vertical barcode + glass sheen (`translateZ(4 + explodeZ * 1.22 * ex)`)
- When `explode == 0`, all plates sit flush together with zero gaps; when `explode == 1`, they pop cleanly apart into real floating glass sheets!

---

## 3. 3-Tier 3D Depth Intensity Presets (`low` / `medium` / `high` — DEFAULT: `high`)

| Tier | `L1` Parallax | `L2` Parallax | `L3` Parallax | Reverse Dolly-Zoom | Dynamic Cast Shadow | Side Angle & Z-Split | `L1` Optical Blur |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`low`（低）** | `±24px` | `±16px` | `±24px` | `L1: +0.04`, `L2: +0.06` | `±11px` | `-16°`, `±45px` | `0.6px` |
| **`medium`（中）** | `±38px` | `±26px` | `±38px` | `L1: -0.02`, `L2: +0.09` | `±19px` | `-24°`, `±76px` | `1.0px` |
| **`high`（高 · 默认）** | `±54px` | `±36px` | `±50px` | `L1: 1.28→1.20`, `L2: 1.14→1.26` | `±28px` | `-32°`, `±105px` | `1.5px` |

> **Zero Black-Edge Rule**: For `high` intensity, ALWAYS set `L1` initial scale `>= 1.28` (retreating to `>= 1.20`) and `L2` initial scale `>= 1.14` (anchored toward any clipped bottom edge via `transform-origin: center 85%`) so extreme parallax swings NEVER pull a black border into frame!
