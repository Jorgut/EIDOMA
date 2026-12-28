#!/usr/bin/env python3
"""Rebuild the family height-alignment sheet + overlay check from characters.json.

Adding a character: append one entry {name, cm, sheet} to characters.json
(sheet = finalized four-view file in this folder), then run this script.
No image regeneration: front views are cropped and composited by true height.
"""
import json, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FEET = 2224, 1406, 1141
PX_PER_CM = 965 / 178  # 178cm figure = 965px on the v5 template
COLORS = [(220,30,30),(30,80,220),(20,160,60),(230,140,0),(160,40,200),(0,170,170),(200,0,140)]

def front_crop(path):
    im = Image.open(path).convert('RGB')
    a = np.array(im).astype(int)
    mask = (a.sum(axis=2) < 720); mask[1150:, :] = False
    sub = mask[:, 78:478]
    rows = np.where(sub.any(axis=1))[0]; cols = np.where(sub.any(axis=0))[0]
    y0, y1 = rows.min(), rows.max(); x0, x1 = 78 + cols.min(), 78 + cols.max()
    crop = im.crop((max(0, x0-4), max(0, y0-4), x1+5, y1+5)).copy()
    ca = np.array(crop)
    near = (ca[:,:,0] > 242) & (ca[:,:,1] > 242) & (ca[:,:,2] > 242)
    ca[near] = 255
    ca[(y1 - (y0-4)) + 3:, :, :] = 255  # strip per-view gold line below feet
    return Image.fromarray(ca), (x0, y0, x1, y1)

def main():
    chars = sorted(json.load(open(os.path.join(HERE, 'characters.json'))), key=lambda c: c['cm'])
    n = len(chars)
    centers = [round(278 + i * (1946 - 278) / max(n - 1, 1)) for i in range(n)]
    canvas = Image.new('RGB', (W, H), 'white')
    overlay = np.full((H, W, 3), 255, dtype=np.uint8)
    for i, (c, cx) in enumerate(zip(chars, centers)):
        crop, (x0, y0, x1, y1) = front_crop(os.path.join(HERE, c['sheet']))
        scale = (c['cm'] * PX_PER_CM) / (y1 - y0 + 1)
        crop = crop.resize((round(crop.width * scale), round(crop.height * scale)), Image.LANCZOS)
        fig_cx = ((x0 + x1) / 2 - (x0 - 4)) * scale
        fig_feet = (y1 - (y0 - 4)) * scale
        canvas.paste(crop, (round(cx - fig_cx), round(FEET - fig_feet)))
        print(c['name'], c['cm'], 'cm ->', round(c['cm'] * PX_PER_CM), 'px')
    d = ImageDraw.Draw(canvas)
    lf = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf', 40)
    for c, cx in zip(chars, centers):
        d.text((cx, 1195), c['name'].upper(), font=lf, fill=(20,20,20), anchor='mm')
        d.text((cx, 1245), f"{c['cm']}cm", font=lf, fill=(90,90,90), anchor='mm')
    d.line([(60, 1292), (2164, 1292)], fill=(176,141,60), width=2)
    df = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 42)
    d.text((W//2, 1352), '  |  '.join(f"{c['name']} {c['cm']}" for c in chars),
           font=df, fill=(30,25,45), anchor='mm')
    out = os.path.join(HERE, 'family-height-alignment-auto.webp')
    canvas.save(out, quality=95)
    print('saved', out)

if __name__ == '__main__':
    main()
