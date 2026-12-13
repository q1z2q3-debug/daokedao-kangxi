# -*- coding: utf-8 -*-
"""田字格：300×300。用法 python3 scripts/fig/grid.py [n...]"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
SERIF = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc'
PAPER=(247,244,238); INK=(37,33,29); LINE=(150,140,126)
CHARS = {1: '康', 2: '熙', 3: '典', 4: '一', 5: '人', 6: '儿', 7: '口', 8: '土', 9: '夊', 10: '子', 11: '山', 12: '干', 13: '心', 14: '戈', 15: '支', 16: '日', 17: '木', 18: '欠', 19: '水', 20: '火', 21: '牛', 22: '玄', 23: '疒', 24: '石', 25: '竹', 26: '糸', 27: '肉', 28: '艸', 29: '虍', 30: '血', 31: '見', 32: '谷', 33: '車', 34: '金', 35: '阜', 36: '頁', 37: '馬', 38: '魚', 39: '鹵'}
SS = 2
def build(n):
    ch = CHARS[n]; S = 300*SS
    img = Image.new('RGB',(S,S),PAPER); d = ImageDraw.Draw(img)
    m = 24*SS
    d.rectangle([m,m,S-m,S-m], outline=INK, width=SS)
    cx = cy = S//2
    for i in range(0, S-2*m, 6*SS):
        d.line([m+i,cy,m+i+3*SS,cy], fill=LINE, width=max(1,SS//2))
        d.line([cx,m+i,cx,m+i+3*SS], fill=LINE, width=max(1,SS//2))
    f = ImageFont.truetype(SERIF, int(S*0.46))
    bb = d.textbbox((0,0), ch, font=f)
    d.text((cx-(bb[2]-bb[0])/2-bb[0], cy-(bb[3]-bb[1])/2-bb[1]), ch, font=f, fill=INK)
    out = os.path.join(os.path.dirname(__file__),'..','..','docs','assets','tian')
    os.makedirs(out, exist_ok=True)
    img.resize((300,300), Image.LANCZOS).save(os.path.join(out,'%03d.png'%n))
    print('grid', n, ch)
if __name__ == '__main__':
    ns = [int(a) for a in sys.argv[1:]] or sorted(CHARS)
    for n in ns: build(n)
