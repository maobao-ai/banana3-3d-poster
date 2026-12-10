#!/usr/bin/env python3
"""Generate a ready-to-render 60fps HyperFrames 3D Spatial Typography Poster from poster_config.json."""

import argparse
import html
import json
import os
import shutil
from PIL import Image


DEPTH_PRESETS = {
    "low":    {"l1X": 24, "l1Y": 11, "l2X": 16, "l2Y": 6,  "l3X": 24, "l3Y": 11, "textX": 5,  "levY": 6,  "levRot": 1.1, "dollyL1":  0.04, "dollyL2": 0.06, "dollyL3": 0.08, "shadowShift": 11, "sideRy": -16, "explodeZ": 48,  "blurL1": 0.6},
    "medium": {"l1X": 38, "l1Y": 17, "l2X": 26, "l2Y": 10, "l3X": 38, "l3Y": 17, "textX": 8,  "levY": 11, "levRot": 1.9, "dollyL1": -0.02, "dollyL2": 0.09, "dollyL3": 0.11, "shadowShift": 19, "sideRy": -24, "explodeZ": 78,  "blurL1": 1.0},
    "high":   {"l1X": 52, "l1Y": 22, "l2X": 34, "l2Y": 12, "l3X": 50, "l3Y": 22, "textX": 10, "levY": 16, "levRot": 2.6, "dollyL1": -0.08, "dollyL2": 0.12, "dollyL3": 0.14, "shadowShift": 28, "sideRy": -32, "explodeZ": 105, "blurL1": 1.5},
}

FONT_THEMES = {
    "editorial": {"display": '"Playfair Display", serif', "spec": '"Montserrat", "Noto Sans SC", sans-serif', "mono": '"JetBrains Mono", monospace'},
    "industrial": {"display": '"Oswald", "Montserrat", sans-serif', "spec": '"Montserrat", "Noto Sans SC", sans-serif', "mono": '"JetBrains Mono", monospace'},
}


def esc(text: str) -> str:
    return html.escape(str(text or "")).replace("\n", "<br/>")


def stage_image(src: str, dst: str, max_h: int = 1440, is_rgba: bool = False) -> tuple[int, int]:
    im = Image.open(src)
    w, h = im.size
    if h > max_h:
        nw = int(round(w * max_h / h))
        im = im.resize((nw, max_h), Image.Resampling.LANCZOS)
    if is_rgba:
        im.convert("RGBA").save(dst, optimize=True)
    else:
        im.convert("RGB").save(dst, quality=94)
    return im.size


def main() -> None:
    parser = argparse.ArgumentParser(description="Build HyperFrames 3D Spatial Typography Poster project.")
    parser.add_argument("--config", required=True, help="Path to poster_config.json")
    parser.add_argument("--font-ttf", default="", help="Optional path to local NotoSansSC-VF.ttf")
    args = parser.parse_args()

    with open(args.config, "r", encoding="utf-8") as f:
        cfg = json.load(f)

    task_dir = os.path.dirname(os.path.abspath(args.config))
    layer_dir = os.path.join(task_dir, "layers")
    vd = os.path.join(task_dir, "video-demo")
    assets_dir = os.path.join(vd, "assets")
    os.makedirs(os.path.join(assets_dir, "fonts"), exist_ok=True)

    # Locate layers
    def resolve_layer(name: str) -> str | None:
        if name in cfg.get("layers", {}) and cfg["layers"][name]:
            p = cfg["layers"][name]
            return p if os.path.isabs(p) else os.path.join(layer_dir, p)
        for ext in (".png", ".jpg", ".jpeg"):
            for cand in (name + ext, name.lower() + ext):
                p = os.path.join(layer_dir, cand)
                if os.path.exists(p):
                    return p
        return None

    l1_src = resolve_layer("L1")
    l2_src = resolve_layer("L2")
    l3_src = resolve_layer("L3")
    if not l1_src or not l2_src:
        raise SystemExit(f"Missing L1 or L2 in {layer_dir}")

    w, h = stage_image(l1_src, os.path.join(assets_dir, "L1.jpg"), is_rgba=False)
    stage_image(l2_src, os.path.join(assets_dir, "L2.png"), is_rgba=True)
    has_l3 = False
    if l3_src:
        stage_image(l3_src, os.path.join(assets_dir, "L3.png"), is_rgba=True)
        has_l3 = True

    # Copy local CJK font if provided
    font_css = ""
    if args.font_ttf and os.path.exists(args.font_ttf):
        shutil.copy2(args.font_ttf, os.path.join(assets_dir, "fonts", "NotoSansSC-VF.ttf"))
        font_css = '@font-face { font-family: "Noto Sans SC"; src: url("assets/fonts/NotoSansSC-VF.ttf") format("truetype"); font-weight: 100 900; font-style: normal; }'

    # Poster card geometry scaled cleanly inside 1920x1080
    card_h = 920
    card_w = int(round(card_h * w / h))
    if card_w > 700:
        card_w = 700
        card_h = int(round(card_w * h / w))

    intensity = cfg.get("depth_intensity", "high").lower()
    if intensity not in DEPTH_PRESETS:
        intensity = "high"
    theme_key = cfg.get("font_style", "editorial").lower()
    fonts = FONT_THEMES.get(theme_key, FONT_THEMES["editorial"])

    accent = cfg.get("accent_color", "#fde8c4")
    accent_glow = cfg.get("accent_glow", "rgba(235, 165, 86, 0.24)")
    bg_center = cfg.get("bg_center", "#1b2432")
    watermark = cfg.get("watermark", "@maobao_ai")
    duration = float(cfg.get("duration", 12.0))
    levitate_l2 = bool(cfg.get("levitate_l2", False))
    l2_origin_y = cfg.get("l2_origin_y", "82%")

    hl = cfg.get("headline", {})
    hl_left = esc(hl.get("left", "VO"))
    hl_right = esc(hl.get("right", "GUE"))
    hl_top = int(hl.get("top_px", 136))
    hl_size = int(hl.get("font_size", 164))
    hl_right_color = hl.get("right_color", "#fffdf9")
    hl_pad_right = int(hl.get("padding_right", 0))

    blocks = cfg.get("blocks", {})
    left_mid = blocks.get("left_mid", {})
    right_mid = blocks.get("right_mid", {})
    bottom_left = blocks.get("bottom_left", {})
    bottom_right = blocks.get("bottom_right", {})
    top_right_tag = blocks.get("top_right_tag", "")
    callouts_data = cfg.get("callouts", [
        {"badge": "LAYER 01", "title": "背景空间 · 无缝补全", "sub": "深层反向推拉，零遮挡破洞"},
        {"badge": "3D TEXT", "title": "中英双层排版 · 双向飞入", "sub": "巨型主标物理夹在主体背后", "highlight": True},
        {"badge": "LAYER 02", "title": "核心主体 · 原生真透明", "sub": "发丝与轮廓毫厘保留，零 AI 变形"},
    ])

    callout_html = "\n".join(
        f'''      <div class="callout-card {'hot' if c.get('highlight') else ''}">
        <span class="c-badge">{esc(c.get('badge','LAYER'))}</span>
        <div>
          <div class="c-title">{esc(c.get('title',''))}</div>
          <div class="c-sub">{esc(c.get('sub',''))}</div>
        </div>
      </div>'''
        for c in callouts_data
    )

    l3_plate_html = '''        <div class="plate plate-l3" id="plateL3">
          <img class="layer-l3" id="layerL3" src="assets/L3.png" />
          <div class="plate-border" id="borderL3"></div>
        </div>''' if has_l3 else ""

    hf_json = {
        "$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
        "registry": "https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry",
        "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"},
        "media": {"autoProxy": False},
        "authoringSkill": "hyperframes",
    }
    with open(os.path.join(vd, "hyperframes.json"), "w", encoding="utf-8") as f:
        json.dump(hf_json, f, indent=2)

    html_out = f'''<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=1920, height=1080" />
  <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
  <style>
    {font_css}
    * {{ margin: 0; padding: 0; box-sizing: border-box; }}
    html, body {{ width: 1920px; height: 1080px; overflow: hidden; background: #06080d; font-family: "Noto Sans SC", "Inter", sans-serif; color: #f8fafc; }}
    #root {{ position: relative; width: 1920px; height: 1080px; overflow: hidden; background: radial-gradient(ellipse 68% 74% at 50% 48%, {bg_center} 0%, #0b0f17 54%, #05070b 100%); }}
    .ambient-orb {{ position: absolute; left: 50%; top: 48%; width: 1220px; height: 920px; transform: translate(-50%, -50%); border-radius: 50%; background: radial-gradient(circle, {accent_glow} 0%, transparent 70%); filter: blur(68px); }}
    .studio-grid {{ position: absolute; inset: 0; background-image: radial-gradient(rgba(235, 240, 250, 0.11) 1px, transparent 1px); background-size: 32px 32px; mask-image: radial-gradient(circle at 50% 48%, rgba(0,0,0,0.8) 0%, transparent 72%); opacity: 0.55; }}
    .watermark {{ position: absolute; left: 46px; top: 30px; z-index: 99; font-family: {fonts['mono']}; font-size: 20px; font-weight: 600; letter-spacing: 0.04em; color: rgba(248, 244, 236, 0.26); text-shadow: 0 1px 8px rgba(0,0,0,0.45); }}
    .poster-slot {{ position: absolute; left: 0; top: 0; width: {card_w}px; height: {card_h}px; z-index: 20; will-change: transform, opacity; }}
    .poster-rig {{ position: relative; width: {card_w}px; height: {card_h}px; transform-style: preserve-3d; }}
    .plate {{ position: absolute; inset: 0; width: {card_w}px; height: {card_h}px; border-radius: 20px; overflow: hidden; backface-visibility: hidden; will-change: transform; }}
    .plate-l1 {{ background: #0a0d12; box-shadow: 0 42px 104px rgba(0,0,0,0.86); }}
    .plate-border {{ position: absolute; inset: 0; border-radius: 20px; border: 1.5px solid rgba(255,255,255,0.22); pointer-events: none; z-index: 20; }}
    .layer-l1, .layer-l2, .layer-l3, .cast-shadow {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
    .layer-l2, .cast-shadow {{ transform-origin: center {l2_origin_y}; }}
    .cast-shadow {{ filter: brightness(0) blur(18px); opacity: 0.44; mix-blend-mode: multiply; pointer-events: none; }}
    .layer-l2 {{ filter: drop-shadow(0 20px 32px rgba(0,0,0,0.44)); }}
    .bottom-scrim {{ position: absolute; inset: 0; pointer-events: none; background: linear-gradient(180deg, transparent 0%, transparent 70%, rgba(5,8,14,0.60) 100%); }}
    .typo-back-inner, .typo-front-inner {{ position: absolute; inset: 0; pointer-events: none; }}
    .headline-giant {{ position: absolute; left: 0; right: 0; top: {hl_top}px; padding-right: {hl_pad_right}px; display: flex; justify-content: center; align-items: baseline; font-family: {fonts['display']}; font-weight: 700; font-size: {hl_size}px; line-height: 0.88; letter-spacing: -0.015em; white-space: nowrap; filter: drop-shadow(0 16px 34px rgba(0,0,0,0.48)); }}
    .hl-left {{ display: inline-block; color: #fffdf9; }}
    .hl-right {{ display: inline-block; color: {hl_right_color}; }}
    .mid-left {{ position: absolute; left: 26px; top: {int(left_mid.get('top_px', 360))}px; text-align: left; }}
    .mid-right {{ position: absolute; right: 26px; top: {int(right_mid.get('top_px', 340))}px; text-align: right; }}
    .blk-title {{ font-size: 28px; font-weight: 800; letter-spacing: 0.06em; color: #fffdf9; text-shadow: 0 4px 18px rgba(0,0,0,0.65); }}
    .blk-en {{ margin-top: 3px; font-family: {fonts['mono']}; font-size: 13px; font-weight: 700; letter-spacing: 0.14em; color: {accent}; text-shadow: 0 2px 12px rgba(0,0,0,0.72); }}
    .blk-sub {{ margin-top: 5px; font-family: {fonts['spec']}; font-size: 11px; line-height: 1.42; letter-spacing: 0.08em; color: rgba(248,250,252,0.92); text-shadow: 0 2px 12px rgba(0,0,0,0.76); }}
    .top-right-tag {{ position: absolute; right: 24px; top: 26px; padding: 5px 12px; border-radius: 4px; background: rgba(10,14,22,0.66); border: 1px solid rgba(255,255,255,0.28); font-family: {fonts['mono']}; font-size: 11px; font-weight: 700; letter-spacing: 0.16em; color: {accent}; }}
    .bot-left {{ position: absolute; left: 26px; bottom: 26px; display: flex; align-items: flex-end; gap: 14px; }}
    .barcode-box {{ width: 44px; height: 86px; background: rgba(255,255,255,0.95); border-radius: 3px; padding: 5px 4px; box-shadow: 0 8px 20px rgba(0,0,0,0.5); }}
    .pm-brand {{ font-family: {fonts['mono']}; font-size: 11px; font-weight: 700; letter-spacing: 0.16em; color: {accent}; text-shadow: 0 2px 10px rgba(0,0,0,0.85); }}
    .pm-name {{ margin-top: 3px; font-size: 19px; font-weight: 800; letter-spacing: 0.04em; color: #ffffff; text-shadow: 0 3px 14px rgba(0,0,0,0.88); }}
    .pm-spec {{ margin-top: 4px; font-size: 12px; color: rgba(226,232,240,0.88); text-shadow: 0 2px 10px rgba(0,0,0,0.88); }}
    .bot-right {{ position: absolute; right: 26px; bottom: 26px; text-align: right; }}
    .slogan-cn {{ font-size: 44px; font-weight: 900; line-height: 1.02; letter-spacing: 0.08em; color: #ffffff; text-shadow: 0 6px 26px rgba(0,0,0,0.84); }}
    .slogan-en {{ margin-top: 5px; font-family: {fonts['spec']}; font-size: 12px; font-weight: 700; letter-spacing: 0.20em; color: {accent}; text-shadow: 0 2px 12px rgba(0,0,0,0.84); }}
    .glass-sheen {{ position: absolute; inset: 0; pointer-events: none; opacity: 0; background: linear-gradient(118deg, transparent 24%, rgba(255,255,255,0.28) 46%, rgba(255,255,255,0.62) 50%, rgba(255,255,255,0.20) 54%, transparent 76%); background-size: 260% 260%; mix-blend-mode: screen; }}
    .callouts {{ position: absolute; left: 1190px; top: 300px; width: 540px; display: flex; flex-direction: column; gap: 22px; z-index: 40; opacity: 0; }}
    .callout-card {{ display: flex; align-items: center; gap: 18px; padding: 17px 22px; border-radius: 18px; background: rgba(12,16,26,0.80); border: 1px solid rgba(255,255,255,0.16); backdrop-filter: blur(16px); }}
    .callout-card.hot {{ border-color: {accent}; box-shadow: 0 0 28px {accent_glow}; }}
    .c-badge {{ font-family: {fonts['mono']}; font-size: 13px; font-weight: 700; padding: 6px 12px; border-radius: 999px; background: rgba(255,255,255,0.10); border: 1px solid rgba(255,255,255,0.25); color: #f8fafc; white-space: nowrap; }}
    .callout-card.hot .c-badge {{ color: {accent}; border-color: {accent}; }}
    .c-title {{ font-size: 20px; font-weight: 700; color: #f8fafc; }}
    .c-sub {{ font-size: 14px; color: rgba(203,213,225,0.72); margin-top: 3px; }}
  </style>
</head>
<body>
  <div id="root" data-composition-id="main" data-start="0" data-duration="{duration:.1f}" data-fps="60" data-width="1920" data-height="1080">
    <div class="studio-grid"></div>
    <div class="ambient-orb"></div>
    <div class="poster-slot" id="posterSlot">
      <div class="poster-rig" id="posterRig">
        <div class="plate plate-l1" id="plateL1">
          <img class="layer-l1" id="layerL1" src="assets/L1.jpg" />
          <div class="plate-border" id="borderL1"></div>
        </div>
        <div class="plate plate-text-back" id="plateTextBack">
          <div class="typo-back-inner" id="typoBackPlane">
            <div class="headline-giant"><span class="hl-left" id="hlLeft">{hl_left}</span><span class="hl-right" id="hlRight">{hl_right}</span></div>
            <div class="mid-left" id="midLeft"><div class="blk-title">{esc(left_mid.get('title',''))}</div><div class="blk-en">{esc(left_mid.get('en',''))}</div><div class="blk-sub">{esc(left_mid.get('sub',''))}</div></div>
            <div class="mid-right" id="midRight"><div class="blk-title">{esc(right_mid.get('title',''))}</div><div class="blk-en">{esc(right_mid.get('en',''))}</div><div class="blk-sub">{esc(right_mid.get('sub',''))}</div></div>
          </div>
          <img class="cast-shadow" id="castShadow" src="assets/L2.png" />
          <div class="plate-border" id="borderText"></div>
        </div>
        <div class="plate plate-l2" id="plateL2">
          <img class="layer-l2" id="layerL2" src="assets/L2.png" />
          <div class="bottom-scrim"></div>
          <div class="plate-border" id="borderL2"></div>
        </div>
{l3_plate_html}
        <div class="plate plate-front" id="plateFront">
          <div class="typo-front-inner" id="typoFrontPlane">
            {f'<div class="top-right-tag" id="topRightTag">{esc(top_right_tag)}</div>' if top_right_tag else ''}
            <div class="bot-left" id="botLeft">
              <div class="barcode-box"><svg width="100%" height="100%" viewBox="0 0 36 80"><g fill="#111"><rect x="4" y="3" width="28" height="3"/><rect x="4" y="9" width="28" height="1.4"/><rect x="4" y="13" width="28" height="3.8"/><rect x="4" y="19" width="28" height="1.5"/><rect x="4" y="23" width="28" height="2.4"/><rect x="4" y="28" width="28" height="4"/><rect x="4" y="35" width="28" height="1.8"/><rect x="4" y="40" width="28" height="3.2"/><rect x="4" y="46" width="28" height="1.4"/><rect x="4" y="51" width="28" height="2.6"/><rect x="4" y="57" width="28" height="3.8"/><rect x="4" y="64" width="28" height="1.5"/><rect x="4" y="69" width="28" height="3.2"/><rect x="4" y="75" width="28" height="2.5"/></g></svg></div>
              <div>
                <div class="pm-brand">{esc(bottom_left.get('brand',''))}</div>
                <div class="pm-name">{esc(bottom_left.get('name',''))}</div>
                <div class="pm-spec">{esc(bottom_left.get('spec',''))}</div>
              </div>
            </div>
            <div class="bot-right" id="botRight">
              <div class="slogan-cn">{esc(bottom_right.get('cn',''))}</div>
              <div class="slogan-en">{esc(bottom_right.get('en',''))}</div>
            </div>
          </div>
          <div class="glass-sheen" id="glassSheen"></div>
        </div>
      </div>
    </div>
    <div class="callouts" id="callouts">
{callout_html}
    </div>
    <div class="watermark">{esc(watermark)}</div>
  </div>
  <script>
    const DEPTH_PRESETS = {json.dumps(DEPTH_PRESETS)};
    const DEPTH = DEPTH_PRESETS["{intensity}"];
    const HAS_L3 = {str(has_l3).lower()};
    const LEVITATE = {str(levitate_l2).lower()};
    const CW = {card_w}, CH = {card_h};

    const $ = id => document.getElementById(id);
    $('layerL1').style.filter = `blur(${{DEPTH.blurL1}}px)`;

    const anim = {{
      t: 0, px: 960, py: 540, pScale: 1.0, pRy: 0, pRx: 0, explode: 0,
      hlLX: -280, hlLO: 0, hlRX: 280, hlRO: 0,
      mlX: -220, mlO: 0, mrX: 220, mrO: 0,
      trX: 180, trO: 0, blX: -240, blO: 0, brX: 240, brO: 0,
      camActive: 0, dolly: 0, sheenO: 0, sheenPos: 0, coO: 0, coX: 40
    }};

    function renderFrame() {{
      const t = anim.t;
      $('posterSlot').style.transform = `translate(${{(anim.px - CW/2).toFixed(2)}}px, ${{(anim.py - CH/2).toFixed(2)}}px) scale(${{anim.pScale.toFixed(4)}})`;
      $('posterRig').style.transform = `perspective(1400px) rotateX(${{anim.pRx.toFixed(3)}}deg) rotateY(${{anim.pRy.toFixed(3)}}deg)`;

      const ex = anim.explode;
      $('plateL1').style.transform       = `translateZ(${{(-DEPTH.explodeZ * 0.94 * ex).toFixed(2)}}px)`;
      $('plateTextBack').style.transform = `translateZ(${{(1 - (HAS_L3 ? DEPTH.explodeZ * 0.18 * ex : 0)).toFixed(2)}}px)`;
      $('plateL2').style.transform       = `translateZ(${{(2 + DEPTH.explodeZ * (HAS_L3 ? 0.48 : 0.96) * ex).toFixed(2)}}px)`;
      if (HAS_L3) $('plateL3').style.transform = `translateZ(${{(3 + DEPTH.explodeZ * 1.02 * ex).toFixed(2)}}px)`;
      $('plateFront').style.transform    = `translateZ(${{(4 + DEPTH.explodeZ * 1.22 * ex).toFixed(2)}}px)`;

      $('borderText').style.opacity = ex > 0.01 ? '1' : '0';
      $('borderL2').style.opacity = ex > 0.01 ? '1' : '0';
      if (HAS_L3) $('borderL3').style.opacity = ex > 0.01 ? '1' : '0';

      const wt = Math.max(0, t - 1.0) * 1.02;
      const camX = Math.sin(wt) * anim.camActive;
      const camY = Math.cos(wt * 0.74) * anim.camActive;
      const d = anim.dolly;

      $('layerL1').style.transform = `translate3d(${{(-camX * DEPTH.l1X).toFixed(2)}}px, ${{( -camY * DEPTH.l1Y).toFixed(2)}}px, 0) scale(${{(1.28 + d * DEPTH.dollyL1).toFixed(4)}})`;
      $('typoBackPlane').style.transform = `translate3d(${{(-camX * DEPTH.textX).toFixed(2)}}px, ${{( -camY * 4.5).toFixed(2)}}px, 0) scale(${{(1.0 + d * 0.04).toFixed(4)}})`;

      $('hlLeft').style.transform = `translate3d(${{anim.hlLX.toFixed(2)}}px, 0, 0)`; $('hlLeft').style.opacity = anim.hlLO.toFixed(4);
      $('hlRight').style.transform = `translate3d(${{anim.hlRX.toFixed(2)}}px, 0, 0)`; $('hlRight').style.opacity = anim.hlRO.toFixed(4);
      $('midLeft').style.transform = `translate3d(${{anim.mlX.toFixed(2)}}px, 0, 0)`; $('midLeft').style.opacity = anim.mlO.toFixed(4);
      $('midRight').style.transform = `translate3d(${{anim.mrX.toFixed(2)}}px, 0, 0)`; $('midRight').style.opacity = anim.mrO.toFixed(4);

      const levY = LEVITATE ? Math.sin(t * 1.65) * DEPTH.levY * anim.camActive : 0;
      const levR = LEVITATE ? Math.sin(t * 1.2) * DEPTH.levRot * anim.camActive : 0;
      const l2x = camX * DEPTH.l2X, l2y = camY * DEPTH.l2Y + levY;
      const l2s = (LEVITATE ? 1.06 : 1.14) + d * DEPTH.dollyL2;
      $('layerL2').style.transform = `translate3d(${{l2x.toFixed(2)}}px, ${{l2y.toFixed(2)}}px, 0) rotate(${{levR.toFixed(3)}}deg) scale(${{l2s.toFixed(4)}})`;

      $('castShadow').style.opacity = (0.44 * anim.hlLO * (1 - ex * 0.72)).toFixed(4);
      $('castShadow').style.transform = `translate3d(${{(l2x - camX * DEPTH.shadowShift + 14).toFixed(2)}}px, ${{(l2y + 20).toFixed(2)}}px, 0) rotate(${{levR.toFixed(3)}}deg) scale(${{(l2s * 1.02).toFixed(4)}})`;

      if (HAS_L3) {{
        $('layerL3').style.transform = `translate3d(${{(camX * DEPTH.l3X).toFixed(2)}}px, ${{(camY * DEPTH.l3Y).toFixed(2)}}px, 0) scale(${{(1.20 + d * DEPTH.dollyL3).toFixed(4)}})`;
      }}

      $('typoFrontPlane').style.transform = `translate3d(${{(camX * 7).toFixed(2)}}px, ${{(camY * 3).toFixed(2)}}px, 0)`;
      if ($('topRightTag')) {{ $('topRightTag').style.transform = `translate3d(${{anim.trX.toFixed(2)}}px, 0, 0)`; $('topRightTag').style.opacity = anim.trO.toFixed(4); }}
      $('botLeft').style.transform = `translate3d(${{anim.blX.toFixed(2)}}px, 0, 0)`; $('botLeft').style.opacity = anim.blO.toFixed(4);
      $('botRight').style.transform = `translate3d(${{anim.brX.toFixed(2)}}px, 0, 0)`; $('botRight').style.opacity = anim.brO.toFixed(4);

      $('glassSheen').style.opacity = anim.sheenO.toFixed(4);
      $('glassSheen').style.backgroundPosition = `${{anim.sheenPos.toFixed(1)}}% ${{anim.sheenPos.toFixed(1)}}%`;
      $('callouts').style.opacity = anim.coO.toFixed(4);
      $('callouts').style.transform = `translate3d(${{anim.coX.toFixed(2)}}px, 0, 0)`;
    }}

    window.__timelines = window.__timelines || {{}};
    const tl = gsap.timeline({{ paused: true, onUpdate: renderFrame }});
    tl.to(anim, {{ t: {duration:.1f}, duration: {duration:.1f}, ease: 'none' }}, 0);
    tl.fromTo(anim, {{ pScale: 0.96 }}, {{ pScale: 1.02, duration: 1.0, ease: 'power2.out' }}, 0);
    tl.to(anim, {{ sheenO: 0.72, sheenPos: 45, duration: 0.36, ease: 'power2.out' }}, 1.05);
    tl.to(anim, {{ sheenO: 0, sheenPos: 112, duration: 0.52, ease: 'power2.in' }}, 1.41);
    tl.to(anim, {{ hlLX: 0, hlLO: 1, duration: 1.05, ease: 'power4.out' }}, 1.15);
    tl.to(anim, {{ hlRX: 0, hlRO: 1, duration: 1.05, ease: 'power4.out' }}, 1.15);
    tl.to(anim, {{ mlX: 0, mlO: 1, duration: 0.92, ease: 'power3.out' }}, 1.50);
    tl.to(anim, {{ mrX: 0, mrO: 1, duration: 0.92, ease: 'power3.out' }}, 1.62);
    tl.to(anim, {{ trX: 0, trO: 1, duration: 0.85, ease: 'power3.out' }}, 1.55);
    tl.to(anim, {{ blX: 0, blO: 1, duration: 0.95, ease: 'power3.out' }}, 1.85);
    tl.to(anim, {{ brX: 0, brO: 1, duration: 1.00, ease: 'power4.out' }}, 1.96);
    tl.to(anim, {{ camActive: 1.0, duration: 1.15, ease: 'power2.inOut' }}, 1.25);
    tl.to(anim, {{ dolly: 1.0, duration: {(duration - 1.8):.1f}, ease: 'sine.inOut' }}, 1.35);
    tl.to(anim, {{ px: 750, pRy: DEPTH.sideRy, pRx: 6, pScale: 0.89, explode: 1.0, duration: 1.05, ease: 'power3.inOut' }}, 5.10);
    tl.to(anim, {{ coO: 1, coX: 0, duration: 0.60, ease: 'power3.out' }}, 5.55);
    tl.to(anim, {{ pRy: DEPTH.sideRy + 6, pRx: 8, duration: 1.65, ease: 'sine.inOut' }}, 6.20);
    tl.to(anim, {{ coO: 0, coX: 30, duration: 0.40, ease: 'power2.in' }}, 8.30);
    tl.to(anim, {{ px: 960, pRy: 0, pRx: 0, pScale: 1.03, explode: 0, duration: 1.10, ease: 'power3.inOut' }}, 8.50);
    window.__timelines['main'] = tl;
    tl.seek(0);
    renderFrame();
  </script>
</body>
</html>
'''
    out_html = os.path.join(vd, "index.html")
    with open(out_html, "w", encoding="utf-8") as f:
        f.write(html_out)
    print(f"Built HyperFrames 3D poster project in: {vd} (intensity={intensity}, card={card_w}x{card_h}, L3={has_l3})")


if __name__ == "__main__":
    main()
