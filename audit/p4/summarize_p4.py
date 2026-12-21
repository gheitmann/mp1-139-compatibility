# -*- coding: utf-8 -*-
import json, os
from PIL import Image, ImageDraw

OUT = r'C:\OpenCode\mp-tools\audit\p4'
skins = ['Titan', 'Apollo', 'Ares', 'Athena', 'Avalon', 'Avallanche', 'Backdrop', 'Black & White 1080', 'Black Glass', 'CLR', 'DefaultWideHD', 'Fidelity 1.4', 'Frames', 'LCARS', 'Maya', 'MayaHD', 'mustayaluca', 'PureVisionHD 1080', 'PureVisionHD 1080 XMAS 2026', 'Reflex', 'StreamedMP', 'TITANIUS', 'XFactor', 'Xface', 'Xtreme', 'aMPed']
rows = []
for arch in ('x64', 'x86'):
    for s in skins:
        p = os.path.join(OUT, f'{arch}-{s}.json')
        if not os.path.exists(p):
            continue
        d = json.load(open(p, encoding='utf-8'))
        png = os.path.join(OUT, f'{arch}-{s}.png')
        im = Image.open(png).convert('RGB')
        w, h = im.size
        px = im.resize((32, 32))
        vals = list(px.getdata())
        nonblack = sum(1 for r, g, b in vals if r + g + b > 30) / len(vals)
        rows.append((arch, s, w, h, d.get('screenshot_bytes', 0), d.get('log_error_count'), d.get('skin_line', '')[40:], round(nonblack, 2)))

for r in rows:
    print(r)

for arch in ('x64', 'x86'):
    cols = 4
    rows_n = (len(skins) + cols - 1) // cols
    thumb_w, thumb_h = 480, 282
    sheet = Image.new('RGB', (thumb_w * cols, (thumb_h + 22) * rows_n), (20, 20, 20))
    dr = ImageDraw.Draw(sheet)
    for i, s in enumerate(skins):
        png = os.path.join(OUT, f'{arch}-{s}.png')
        if not os.path.exists(png):
            continue
        im = Image.open(png).convert('RGB').resize((thumb_w, thumb_h))
        x = (i % cols) * thumb_w
        y = (i // cols) * (thumb_h + 22)
        sheet.paste(im, (x, y + 22))
        dr.text((x + 5, y + 4), s, fill=(255, 255, 255))
    sheet.save(os.path.join(OUT, f'contact-{arch}.png'))
    print('sheet saved', arch, len(skins), 'skins')
