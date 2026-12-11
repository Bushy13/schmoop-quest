# Whiskey's colours, matched to the user's photos of her: a pale silver-cream coat, a charcoal-grey
# muzzle fading up the face, darker grey ears and light grey speckles along the back (grizzled).
# Works on the B7 shape; brightness rank picks the shade so Sprite Fusion's shading is kept.
import sys, os, colorsys, bisect, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', '..'))
from pngio import read, write
A = os.path.join(HERE, 'approval')
L = lambda p: colorsys.rgb_to_hls(p[0] / 255, p[1] / 255, p[2] / 255)[1]
hexc = lambda h: (int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16))
src, grey = (read(os.path.join(A, n))[2] for n in ('bean_7.png', 'whiskey_7.png'))
COAT = [hexc(c) for c in ('#8f8676', '#b1a894', '#c9c1ad', '#dbd4c2', '#e8e3d5', '#f4f1e8')]   # silver-cream
MUZZLE = [hexc(c) for c in ('#3e3d3c', '#555352', '#6d6a66', '#88847d', '#a29d93')]          # charcoal grey
EAR = [hexc(c) for c in ('#5a5651', '#6f6a63', '#868079', '#9c968d')]
SPECK = [hexc(c) for c in ('#9a9995', '#b0afab')]
body = sorted(L(p) for r in src for p in r if p[3] and L(p) >= 0.12)
rank = lambda p: bisect.bisect_left(body, L(p)) / len(body)
pick = lambda ramp, q: ramp[min(len(ramp) - 1, int(q * len(ramp)))]
SPANS = {2: (48, 51), 3: (47, 50), 4: (46, 49), 5: (46, 49), 6: (46, 49), 7: (47, 50), 8: (45, 46), 9: (46, 47), 10: (47, 49)}
ears = {(x, y) for y, (a, b) in SPANS.items() for x in range(a, b + 1)}
H, W = len(src), len(src[0])
top = [next((y for y in range(H) if src[y][x][3]), H) for x in range(W)]
rnd = random.Random(7)
def muzzle_mix(x, y):
    """0 = coat, 1 = full charcoal: strongest round the nose and mouth, fading back past the eye."""
    if y > 16 or x < 49:
        return 0
    return max(0.0, min(1.0, (x - 49) / 8)) * (1 if y >= 6 else 0.7)
out = []
for y in range(H):
    o = []
    for x in range(W):
        p = src[y][x]
        if not p[3] or L(p) < 0.12:
            o.append(p); continue
        q = rank(p)
        if (x, y) in ears:
            c = pick(EAR, q)
        else:
            c = pick(COAT, q)
            m = muzzle_mix(x, y)
            if m and rnd.random() < 0.35 + 0.65 * m:
                c = pick(MUZZLE, q)
            elif 8 <= x <= 44 and y - top[x] <= 4 and rnd.random() < 0.3:   # the grizzled back
                c = SPECK[rnd.random() < 0.5]
        o.append(c + (p[3],))
    out.append(o)
write(os.path.join(HERE, 'whiskey_preview.png'), out)
