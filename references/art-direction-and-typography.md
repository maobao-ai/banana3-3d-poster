# Commercial Art Direction, Typography & 3D Depth Reference

## 0. Dynamic Scene-Agnostic Layer Analysis

NEVER default blindly to "portrait = 2 layers". For ANY input image (outdoor, indoor, studio, street, nature, product), inspect the full scene from **far → near** and determine the optimal layer count (2–4+ layers):

- **Scan for Depth Discontinuities (Behind AND In Front of the Hero)**: Don't stop after separating the hero subject! Check whether the remaining scene contains additional natural depth breaks (e.g., distant sky/horizon/blurred backdrop vs. midground architecture/ground/furniture/stage props; or foreground framing elements closer to the lens). Whenever clear depth planes exist, split them separately to maximize spatial parallax rather than collapsing the whole environment into a single flat background.

---

## 1. The 5-Dimension Selling-Point-Driven Copy & Art Direction Framework

Before writing a single line of HTML/CSS for a 3D spatial poster, first analyze **what the product is selling** (material, silhouette, technology, lifestyle benefit), then explicitly plan all **5 dimensions** — **Copy Content, Font Pairing, Layout Geometry, Visual Styling, and Z-Layer Assignment**:

### Dimension 1 — Copy Content (Product Selling-Point Driven)
- **BANNED**: Generic filler text, red discount stickers, "限时抢购", "爆款推荐", "9.9包邮", cluttered text walls.
- **REQUIRED**: Derive every English and Chinese line directly from the product's visual & functional selling points:
  - **Eyewear (`SOLAR`)**: `AERO-04 · UV400` / `超广角镜框` / `无界视野 · POLARIZED` / `破界视角`
  - **Sneakers (`AIR 01`)**: `零重力缓震科技` / `ULTRA-LIGHT CUSHION` / `踏空而行`
  - **3C Denim Headphones (`SONiQ`)**: `BEYOND NOISE` / `PURE SOUND` / `LISTEN NOW` / `丹宁限定 · ANC`
  - **Fashion Magazine (`VOGUE`)**: `服饰与美容` / `NEW ERA · 摩登建筑美学` / `摩登新纪`
- **Language Modes**: Default to **Bilingual Chinese-English (`中英混排`)**; adapt cleanly to pure English or pure Chinese if requested.

### Dimension 2 — Category → Font Family Pairing
| Category | Primary Back Display Font | Secondary / Spec Font | Chinese Pairing | Reference Feel |
| :--- | :--- | :--- | :--- | :--- |
| **High-Fashion Magazine** (Editorial Portrait / Architecture) | `Playfair Display` (700/900 Didone serif) | `Montserrat` / `Inter` | `Noto Serif SC` + `Noto Sans SC` | *VOGUE* / *Harper's Bazaar* |
| **Eyewear / Y2K Streetwear** | `Syne` (800 wide avant-garde) or `Oswald` | `Space Grotesk` / `JetBrains Mono` | `Noto Sans SC` (800/900) | *Gentle Monster* / *Oakley* |
| **Sneakers / Sports / Athletic** | `Space Grotesk` (700) / `Oswald` (700 heavy) | `JetBrains Mono` (700) | `Noto Sans SC` (800/900) | *Nike SNKRS* / *Off-White* |
| **3C Audio / Hardware / Tech** | `Orbitron` (800/900 wide squared geometric) | `Inter` / `Michroma` | `Noto Sans SC` (600/800) | *Apple AirPods Max* / *Sony* / *boAt* |
| **Eastern Cinema / Fantasy / Wuxia** | `Playfair Display` or `Noto Serif SC` | `Montserrat` | `Noto Serif SC` / `Noto Sans SC` | *Ghost of Tsushima* / Film Posters |

### Dimension 3 — Layout Geometry & The 20%–35% Golden Occlusion Law
- **Silhouette-Driven Placement**: Match layout geometry to the subject's real contours and negative space:
  - **Hollow Arch / Headband Opening** (headphones, raised arm holding sunglasses): Thread the giant display headline behind the arch and optionally frame a crisp CTA pill right inside the open window.
  - **Editorial Portrait / Standing Model**: Anchor masthead at top with 20%–35% hair/head overlap, flank with left/right editorial blocks, and anchor issue/model nameplate + hero slogan at bottom corners.
  - **Isolated Floating Product** (sneakers, bottles, gadgets): Keep clean breathing room around the product silhouette; NEVER bury a second big back-layer word behind a wide torso/shoe body where 70%+ gets occluded into illegible fragments.
- **20%–35% Golden Occlusion Law**: The back hero headline MUST remain **instantly readable within 0.2 seconds**; overlap ONLY 20%–35% of the letters.
- **Bilateral Kinetic Entrance**: Slide left-side elements from the left edge and right-side elements from the right edge (or counter-slide stacked lines left vs. right) into lock.

### Dimension 4 — Visual Styling & Highlight Color Sampling
- **NEVER invent random clashing neon colors!** Sample accent colors directly from the image's real highlights and material finish:
  - Warm autumn sunlight / caramel fabric → Champagne Gold (`#fde8c4`)
  - Clear sky / metallic silver chrome → Glacial Sky Blue (`#7dd3fc`) + Crisp White
  - Molten amber studio rim light / canyon rocks → Fiery Amber (`#fb923c` → `#fff5e6` gradient)
  - Indigo denim / midnight studio cyclorama → Brushed Silver Metallic gradient (`#ffffff → #8a9cb6`) + Smoked Chrome vertical fade (`rgba(196,214,242,0.8) → rgba(16,32,68,0.03)`) + Frosted Dark-Navy Glass CTA Pill
- Keep clean studio floors free of unnecessary footer text when minimalist product elegance works better (e.g., luxury 3C hardware shots).

### Dimension 5 — Explicit Z-Layer Assignment (Front + Back Sandwich — CRITICAL!)
- **NEVER place all typography behind the hero subject (`L2`)** — doing so flattens spatial depth and makes the poster feel one-dimensional!
- Explicitly assign EVERY text element in `poster_config.json` to either the **Back Layer** or the **Front Foreground Layer** so the subject is **physically sandwiched BETWEEN back and front typography**:

| Spatial Plane | Z-Order vs. Subject (`L2`) | Parallax Speed | What Belongs Here |
| :--- | :--- | :--- | :--- |
| **`plate-text-back`（背后文字层）** | **Behind `L2` (`Z < L2`)** | Slower than `L2` (e.g. `±8px`) | **ONLY** the giant hero display word(s) (`VOGUE`, `SOLAR`, `AIR 01`, `PURE / SOUND`) + optional inside-arch CTA pill (`LISTEN NOW`) that interact physically with the subject's silhouette & cast shadows. |
| **`plate-l2`（主角层）** | **Middle (`Z = L2`)** | Medium (`±16–36px`) | Native RGBA isolated hero portrait or product. |
| **`plate-front`（前景文字层）** | **Physically IN FRONT of `L2` (`Z > L2`)** | **Faster than `L2`** (e.g. `±24–42px`) | Brand wordmarks (`SONiQ`), top-left/top-right selling-point & spec badges (`AERO-04 · UV400`, `零重力缓震科技`, `丹宁限定 · ANC`), mid selling-point callouts (`超广角镜框`, `无界视野`), model/edition nameplates, and bottom Chinese hero slogans (`破界视角`, `踏空而行`). |

> **Why this works**: When the 3D camera pans or explodes into angled glass plates, viewers immediately perceive **3+ distinct depth planes** (`Background` ← `Back Giant Headline` ← `Subject` ← `Front Commercial Copy`), creating unmistakable luxury ad dimensionality.

---

## 2. True 3D Multi-Plate Architecture (Preventing CSS Flattening!)

To achieve **real 3D multi-plate physical separation** during the 32° side inspection:
- Place `perspective(1400px) rotateX(...) rotateY(...)` + `transform-style: preserve-3d` directly on `.poster-rig`.
- **NEVER** wrap all layers inside a single `overflow: hidden` parent! Instead, make each depth plane its own sibling `.plate` (`width: W; height: H; overflow: hidden; border-radius: 20px;`) directly under `.poster-rig`:
  - `plate-l1`: `L1` clean background + atmospheric glow (`translateZ(-explodeZ * 0.92 * ex)`)
  - `plate-text-back`: Giant sandwiched headline + dynamic `L2` cast shadow (`translateZ(1px)`)
  - `plate-l2`: Native RGBA hero cutout (`translateZ(2 + explodeZ * 0.96 * ex)`)
  - `plate-l3` *(optional)*: Extreme foreground framing objects like boulders/foliage (`translateZ(3 + explodeZ * 1.05 * ex)`)
  - `plate-front`: Front foreground ad copy + model/edition nameplate + glass sheen (`translateZ(4 + explodeZ * 1.22 * ex)`)
- When `explode == 0`, all plates sit flush together with zero gaps; when `explode == 1`, they pop cleanly apart into real floating glass sheets!

---

## 3. 3-Tier 3D Depth Intensity Presets (`low` / `medium` / `high` — DEFAULT: `high`)

| Tier | `L1` Parallax | `L2` Parallax | `L3` Parallax | Reverse Dolly-Zoom | Dynamic Cast Shadow | Side Angle & Z-Split | `L1` Optical Blur |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`low`（低）** | `±24px` | `±16px` | `±24px` | `L1: +0.04`, `L2: +0.06` | `±11px` | `-16°`, `±45px` | `0.6px` |
| **`medium`（中）** | `±38px` | `±26px` | `±38px` | `L1: -0.02`, `L2: +0.09` | `±19px` | `-24°`, `±76px` | `1.0px` |
| **`high`（高 · 默认）** | `±54px` | `±36px` | `±50px` | `L1: 1.28→1.20`, `L2: 1.14→1.26` | `±28px` | `-32°`, `±105px` | `1.5px` |

> **Zero Black-Edge Rule**: For `high` intensity, ALWAYS set `L1` initial scale `>= 1.28` (retreating to `>= 1.20`) and `L2` initial scale `>= 1.14` (anchored toward any clipped bottom edge via `transform-origin: center 85%`) so extreme parallax swings NEVER pull a black border into frame!
