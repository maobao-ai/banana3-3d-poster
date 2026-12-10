#!/usr/bin/env python3
"""Verify native RGBA layers and generate a side-by-side composite QA sheet."""

import argparse
import glob
import json
import os
from PIL import Image, ImageDraw
import numpy as np


def find_layers(layer_dir: str) -> list[tuple[str, str]]:
    found = []
    for idx in range(1, 7):
        for pat in (f"L{idx}.png", f"L{idx}.jpg", f"L{idx}.jpeg", f"l{idx}.png", f"l{idx}.jpg", f"l{idx}.jpeg"):
            p = os.path.join(layer_dir, pat)
            if os.path.exists(p):
                found.append((f"L{idx}", p))
                break
    return found


def make_checkerboard(w: int, h: int, cell: int = 16) -> Image.Image:
    cb = np.zeros((h, w, 3), dtype=np.uint8)
    for y in range(0, h, cell):
        for x in range(0, w, cell):
            v = 36 if ((x // cell + y // cell) % 2 == 0) else 52
            cb[y : y + cell, x : x + cell] = v
    return Image.fromarray(cb, "RGB").convert("RGBA")


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify RGBA layers and build composite QA sheet.")
    parser.add_argument("--task-dir", required=True, help="Task workspace directory")
    args = parser.parse_args()

    task_dir = os.path.abspath(args.task_dir)
    layer_dir = os.path.join(task_dir, "layers")
    qa_dir = os.path.join(task_dir, "qa")
    os.makedirs(qa_dir, exist_ok=True)

    layers = find_layers(layer_dir)
    if len(layers) < 2:
        raise SystemExit(f"Need at least L1 and L2 in {layer_dir}, found: {layers}")

    orig = Image.open(os.path.join(task_dir, "original_clean.png")).convert("RGB")
    ref_im = Image.open(layers[-1][1])
    rw, rh = ref_im.size
    pw = 340
    ph = int(round(pw * rh / rw))
    cb = make_checkerboard(pw, ph)

    report = []
    panels = [("Original", orig.resize((pw, ph), Image.Resampling.LANCZOS))]
    recomp = None

    for lid, path in layers:
        im = Image.open(path)
        arr = np.array(im)
        has_alpha = im.mode == "RGBA"
        zero_pct = round(float((arr[:, :, 3] == 0).mean() * 100), 1) if has_alpha else 0.0
        report.append({
            "layer": lid,
            "file": os.path.basename(path),
            "size": list(im.size),
            "mode": im.mode,
            "alpha_zero_pct": zero_pct,
            "alpha_ok": True if lid == "L1" else (has_alpha and zero_pct > 5.0),
        })
        im_rgba = im.convert("RGBA").resize((pw, ph), Image.Resampling.LANCZOS)
        recomp = im_rgba if recomp is None else Image.alpha_composite(recomp, im_rgba)
        if lid == "L1":
            panels.append((f"{lid} Background", im_rgba.convert("RGB")))
        else:
            panels.append((f"{lid} (RGBA {zero_pct}%)", Image.alpha_composite(cb, im_rgba).convert("RGB")))

    panels.append(("Re-Composited", recomp.convert("RGB")))

    sheet = Image.new("RGB", (pw * len(panels), ph + 44), (12, 16, 26))
    draw = ImageDraw.Draw(sheet)
    for i, (label, img) in enumerate(panels):
        sheet.paste(img, (i * pw, 44))
        draw.text((i * pw + 12, 14), label, fill=(240, 245, 255))

    qa_path = os.path.join(qa_dir, "qa_layers_composite.png")
    sheet.save(qa_path)
    print(json.dumps({"qa_sheet": qa_path, "layers": report}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
