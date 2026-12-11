# Shrinks pixel art by a factor k < 1 without the broken outlines of nearest-neighbour: each new pixel
# looks at the block of source pixels it covers, is solid if most of them are, and takes whichever of
# those source colours is closest to the block's average (so only the sprite's own colours are used,
# and the dark outline survives where it's the block's main colour).
def shrink(px, k, keep_dark=True):
    H, W = len(px), len(px[0])
    nw, nh = max(1, round(W * k)), max(1, round(H * k))
    out = []
    for y in range(nh):
        y0, y1 = int(y / k), max(int(y / k) + 1, int((y + 1) / k))
        row = []
        for x in range(nw):
            x0, x1 = int(x / k), max(int(x / k) + 1, int((x + 1) / k))
            block = [px[yy][xx] for yy in range(y0, min(H, y1)) for xx in range(x0, min(W, x1))]
            solid = [p for p in block if p[3]]
            if len(solid) * 2 < len(block) or not solid:
                row.append((0, 0, 0, 0)); continue
            dark = [p for p in solid if p[0] + p[1] + p[2] < 120]
            if keep_dark and dark and len(dark) * 3 >= len(solid):   # an outline crossing the block: keep it
                row.append(dark[0]); continue
            m = [sum(p[i] for p in solid) / len(solid) for i in range(3)]
            best = min(solid, key=lambda p: sum((p[i] - m[i]) ** 2 for i in range(3)))
            row.append(best[:3] + (255 if best[3] == 255 else best[3],))
        out.append(row)
    return out
