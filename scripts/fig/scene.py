# -*- coding: utf-8 -*-
"""图一·纸本：1328×699。大字部首，右栏卷次/集/部数/字例，朱色一句。
用法 python3 scripts/fig/scene.py [n...]
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
from data import DATA

SERIF = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc'
PAPER = (247, 244, 238)
INK = (37, 33, 29)
ZHE = (153, 68, 51)
FADE = (124, 109, 92)
LINE = (205, 193, 175)
W, H = 1328, 699
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'docs', 'assets', 'fig1')


def f(size):
    return ImageFont.truetype(SERIF, size)


def draw(n):
    d = [x for x in DATA if x['no'] == n][0]
    img = Image.new('RGB', (W, H), PAPER)
    dr = ImageDraw.Draw(img)
    dr.rectangle([36, 36, W - 36, H - 36], outline=LINE, width=1)
    dr.rectangle([46, 46, W - 46, H - 46], outline=LINE, width=1)
    big = f(300)
    bb = dr.textbbox((0, 0), d['h0'], font=big)
    dr.text((330 - (bb[2] - bb[0]) / 2 - bb[0], 286 - (bb[3] - bb[1]) / 2 - bb[1]),
            d['h0'], font=big, fill=INK)
    xk, xv, y = 610, 706, 112
    lab, val = f(28), f(31)
    rows = []
    if d['juan']:
        rows.append(('卷次', '卷%s' % d['juan']))
        rows.append(('集名', d['ji'].split('·')[0].strip()))
        rows.append(('部數', '%d 部' % d['nh']))
    else:
        rows.append(('篇次', d['ji']))
    for k, v in rows:
        dr.text((xk, y), k, font=lab, fill=FADE)
        dr.text((xv, y - 4), v, font=val, fill=INK)
        y += 68
    ex = d['ex'][:3]
    if ex:
        dr.text((xk, y), '字例', font=lab, fill=FADE)
        dr.text((xv, y - 4), '・'.join(ex), font=val, fill=INK)
    dr.text((96, 486), d['key'], font=f(38), fill=ZHE)
    dr.line([96, 566, 620, 566], fill=LINE, width=1)
    dr.text((96, 584), '润泽说 道可道之康熙字典　四十二卷　第 %d 课' % n, font=f(22), fill=FADE)
    os.makedirs(OUT, exist_ok=True)
    img.save(os.path.join(OUT, '%03da-tu1.jpg' % n), quality=88, optimize=True, progressive=True)
    print('fig1', n, d['h0'])


if __name__ == '__main__':
    ns = [int(a) for a in sys.argv[1:]] or [x['no'] for x in DATA]
    for n in ns:
        draw(n)
