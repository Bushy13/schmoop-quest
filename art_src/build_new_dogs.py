# The five new dogs (2026-12): Merlin, Bean, Whiskey, Sparkles and Dashy, from the Sprite Fusion
# outputs in spritefusion/newdogs/<dog>/<animation>/. Called by build_dog_sheets.py, which writes them
# into js/art/dogsheets.js next to Harley and Bobbin (whose sheets this file doesn't touch).
#
# Each new dog has its own cell size (bigger dogs, bigger cells) with the feet 4 pixels above the
# bottom, in the middle; and its own row list (DOG_SHEET.dogRows), since its strips can have
# different frame counts from Harley's.
#   Merlin and Bean are used at the size Sprite Fusion drew them (about 1.36x and 1.11x Harley).
#   Whiskey is Bean's frames recoloured (to match the user's photos of her) and shrunk to Harley's size.
#   Sparkles and Dashy are shrunk to about 0.88x Harley.
import os, sys, colorsys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from pngio import read, write
from pxshrink import shrink

ND = os.path.join(HERE, 'spritefusion', 'newdogs')
HARLEY_SIDE_H, HARLEY_FRONT_H = 47, 41   # Harley's standing height side-on and from the front (pixels)
L = lambda p: colorsys.rgb_to_hls(p[0] / 255, p[1] / 255, p[2] / 255)[1]
hexc = lambda h: (int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16))

DOGS = {
    #            frames from   approved side sprite             size vs Harley  cell      raincoat
    'merlin':   dict(src='merlin',   side='preview_merlin/out_00.png', rel=1.36, cell=(100, 100), coat=False),
    'bean':     dict(src='bean',     side='preview_bean/out_00.png',   rel=1.11, cell=(84, 84),   coat=True),
    'whiskey':  dict(src='bean',     side='preview_bean/out_00.png',   rel=1.0,  cell=(76, 76),   coat=True, paint='whiskey'),
    'sparkles': dict(src='sparkles', side='sparkles_edit1/out_00.png', rel=0.88, cell=(64, 66),   coat=True),
    'dashy':    dict(src='dashy',    side='preview_dashy/out_07.png',  rel=0.88, cell=(64, 66),   coat=False),
}
# Some animations start with the dog getting into the pose (head going down, crouching): for the
# looping ones, the frames from here on are the loop. Filled in per dog after looking at the strips.
# A number is the first frame of the loop; (first, end) also drops the frames from `end` on.
TRIM = {
    'merlin': {'sniff': 3, 'sprint': (2, 7), 'nervous': 3, 'slow': 3, 'tug': 3, 'shake': 3, 'dig': (2, 7),
               'roll': 4, 'stand': 4},
    'bean': {'sniff': 3, 'sprint': (3, 7), 'nervous': 4, 'slow': 4, 'tug': 2, 'shake': 3, 'dig': (2, 7), 'roll': 4, 'stand': 3},
    'sparkles': {'sniff': 2, 'nervous': 4, 'tug': 2, 'shake': 2, 'dig': (2, 6), 'roll': 4, 'stand': 2},
    'dashy': {'sniff': 3, 'nervous': 2, 'tug': 2, 'shake': 2, 'dig': (2, 7), 'roll': 3, 'stand': 2},
}
FRAMES = {'squat': 16, 'tug': 16, 'shake': 16}
# Round 4 strips (folders ending in 2, and the raincoat on every move): the ones the user approved
# take over from the originals. PREFER maps a move's folder to the folder to use instead.
# (2026-12-13: the user found the round 4 sprints looked like trotting and the sneaks weren't low,
# so the original strips are back: nothing is preferred.)
PREFER = {}
# Trims for particular strip folders (first frame kept, end frame not), used ahead of TRIM
TRIM_DIR = {'bean': {'coat_sprint': (2, 7)}}  # (frame 2's legs-out stretch makes the gallop read)
# A move built from hand-picked frames, mixed from the old strip and the round 4 one: (folder, frame).
# Bean's old sprint has three stretched frames and no gathered one, so it read as one held pose: the
# round 4 strip's fully gathered frame goes in where the legs come back under.
SEQ = {'bean': {'sprint': [('sprint', 3), ('sprint', 4), ('sprint', 5), ('sprint', 6), ('sprint2', 4)]}}

def mixed(src, picks):
    """Frames from several strips, the borrowed ones moved so they stand on the same ground and sit
    in the same place as the frames from the first strip."""
    strips = {f: strip_frames(src, f, 8) for f, _ in picks}
    base = picks[0][0]
    ground = bbox(strips[base][0])[3]
    own = [bbox(strips[base][i]) for f, i in picks if f == base]
    cx = sum((b[0] + b[2]) / 2 for b in own) / len(own)
    out = []
    for f, i in picks:
        fr = strips[f][i]
        if f != base:
            b = bbox(fr)
            dx, dy = round(cx - (b[0] + b[2]) / 2), ground - bbox(strips[f][0])[3]
            H, W = len(fr), len(fr[0])
            fr = [[fr[y - dy][x - dx] if 0 <= y - dy < H and 0 <= x - dx < W else (0, 0, 0, 0) for x in range(W)] for y in range(H)]
        out.append(fr)
    return out, ground
# The strips TRIM was written for (a new strip in another folder isn't trimmed unless TRIM_DIR says so)
OLD_STRIPS = {'run', 'sprint', 'sniff', 'nervous', 'squat', 'sitDown', 'happy', 'slow', 'tug', 'shake', 'dig', 'carry',
              'roll', 'stand', 'shakeWet', 'woof', 'drink', 'coat_run', 'coat_sprint', 'coat_squat'}

def drop_repeats(frames, limit=0.02):
    """Takes out a frame that's all but the same as the one before it (it makes the animation stutter)."""
    def diff(a, b):
        n = d = 0
        for ra, rb in zip(a, b):
            for pa, pb in zip(ra, rb):
                if pa[3] or pb[3]:
                    n += 1
                    if pa[3] != pb[3] or sum(abs(pa[k] - pb[k]) for k in range(3)) > 30: d += 1
        return d / n if n else 0
    out = [frames[0]]
    for f in frames[1:]:
        if diff(out[-1], f) >= limit: out.append(f)
    if len(out) > 2 and diff(out[-1], out[0]) < limit: out.pop()
    return out if len(out) >= 2 else frames
# Bean's shake never had the rope in it (twice), so his tug strip (rope in his jaws, head going) stands in
USE_INSTEAD = {'bean': {'shake': 'tug'}}

def bbox(px):
    pts = [(x, y) for y, r in enumerate(px) for x, p in enumerate(r) if p[3]]
    if not pts:
        return 0, 0, 0, 0
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return min(xs), min(ys), max(xs), max(ys)

def clean_specks(f, keep=12, only_biggest=False):
    """Removes little loose blobs of pixels (fewer than `keep`) that aren't part of the dog; with
    only_biggest, everything but the dog itself (the biggest blob)."""
    H, W = len(f), len(f[0])
    seen, out, blobs = set(), [list(r) for r in f], []
    for y in range(H):
        for x in range(W):
            if f[y][x][3] == 0 or (x, y) in seen:
                continue
            blob, todo = [], [(x, y)]
            seen.add((x, y))
            while todo:
                cx, cy = todo.pop(); blob.append((cx, cy))
                for nx in (cx - 1, cx, cx + 1):
                    for ny in (cy - 1, cy, cy + 1):
                        if 0 <= nx < W and 0 <= ny < H and f[ny][nx][3] and (nx, ny) not in seen:
                            seen.add((nx, ny)); todo.append((nx, ny))
            blobs.append(blob)
    big = max(blobs, key=len) if blobs else []
    for blob in blobs:
        if len(blob) < keep or (only_biggest and blob is not big):
            for bx, by in blob:
                out[by][bx] = (0, 0, 0, 0)
    return out

def strip_file(folder):
    """The animation strip in an output folder: the wide image (the other output is its first frame)."""
    best = None
    for n in sorted(os.listdir(folder)):
        if n.endswith('.png'):
            W, H, px = read(os.path.join(folder, n))
            if W > H and (best is None or W > best[0]):
                best = (W, H, px)
    return best

def strip_frames(dog, name, n=None):
    W, H, px = strip_file(os.path.join(ND, dog, name))
    n = n or FRAMES.get(name.replace('coat_', ''), 8)
    fw = W // n
    return [[row[i * fw:(i + 1) * fw] for row in px] for i in range(n)]

def still(path):
    return [read(os.path.join(ND, path))[2]]

# ---- Whiskey: Bean's frames in her own colours (matched to the user's photos) ----
W_COAT = [hexc(c) for c in ('#8f8676', '#b1a894', '#c9c1ad', '#dbd4c2', '#e8e3d5', '#f4f1e8')]
W_MUZZLE = [hexc(c) for c in ('#3e3d3c', '#555352', '#6d6a66', '#88847d', '#a29d93')]
W_EAR = [hexc(c) for c in ('#5a5651', '#6f6a63', '#868079', '#9c968d')]
W_SPECK = [hexc(c) for c in ('#9a9995', '#b0afab')]
_ranks = None
def whiskey_ranks():
    global _ranks
    if _ranks is None:
        px = read(os.path.join(ND, DOGS['bean']['side']))[2]
        _ranks = sorted(L(p) for r in px for p in r if p[3] and L(p) >= 0.12)
    return _ranks

def is_prop(p):
    """The red rope toy, the blue water drops and the yellow raincoat are left as drawn."""
    h, l, s = colorsys.rgb_to_hls(p[0] / 255, p[1] / 255, p[2] / 255)
    return s > 0.45 and ((h < 0.03 or h > 0.93) or 0.5 <= h <= 0.7 or 0.12 <= h <= 0.17 and l > 0.4)

def paint_whiskey(f, view):
    import bisect
    ranks = whiskey_ranks()
    q = lambda p: bisect.bisect_left(ranks, L(p)) / len(ranks)
    pick = lambda ramp, p: ramp[min(len(ramp) - 1, int(q(p) * len(ramp)))]
    H, W = len(f), len(f[0])
    x0, y0, x1, y1 = bbox(f)
    out = [list(r) for r in f]
    dark = lambda x, y: f[y][x][3] and L(f[y][x]) < 0.12
    ears, mix = set(), {}
    if view == 'side':
        # The nose: the furthest-forward pixel in the top half of the dog
        band = range(y0, y0 + (y1 - y0) // 2 + 1)
        nx, ny = max(((x, y) for y in band for x in range(W) if f[y][x][3]), key=lambda p: (p[0], -p[1]))
        for y in range(H):
            for x in range(W):
                if f[y][x][3] and abs(y - ny) <= 9 and x >= nx - 12:
                    mix[(x, y)] = min(1.0, (x - (nx - 12)) / 8)
        # The ear flap sits a fixed way back from the nose (measured on Bean's own side sprite: 14 to 18
        # pixels behind the nose tip, from 8 above it down to its level, with the tip a little lower)
        for y in range(max(0, ny - 8), min(H, ny + 2)):
            a, b = (nx - 18, nx - 14) if y <= ny - 1 else (nx - 17, nx - 15)
            for x in range(max(0, a), min(W, b + 1)):
                if f[y][x][3] and not dark(x, y):
                    ears.add((x, y))
    elif view == 'down':
        cx = (x0 + x1) / 2
        for y in range(H):
            for x in range(W):
                if f[y][x][3] and y0 + 10 <= y <= y0 + 22 and abs(x - cx) <= 5:
                    mix[(x, y)] = 1 - abs(x - cx) / 7
                if f[y][x][3] and y0 <= y <= y0 + 14 and abs(x - cx) >= 8:
                    ears.add((x, y))
    else:
        cx = (x0 + x1) / 2
        ears = {(x, y) for y in range(y0, y0 + 10) for x in range(W) if f[y][x][3] and abs(x - cx) >= 6}
    top = [next((y for y in range(H) if f[y][x][3]), H) for x in range(W)]
    for y in range(H):
        for x in range(W):
            p = f[y][x]
            if not p[3] or L(p) < 0.12 or is_prop(p):
                continue
            if (x, y) in ears:
                c = pick(W_EAR, p)
            else:
                c = pick(W_COAT, p)
                m = mix.get((x, y), 0)
                # a fixed scatter (by position under the back line) so the speckles don't flicker
                h = (x * 73856093 ^ (y - top[x]) * 19349663) & 1023
                if m and h < 1023 * (0.35 + 0.65 * m):
                    c = pick(W_MUZZLE, p)
                elif view == 'side' and x0 + (x1 - x0) * 0.15 <= x <= x0 + (x1 - x0) * 0.7 and y - top[x] <= 4 and h < 300:
                    c = W_SPECK[h & 1]
            out[y][x] = c + (p[3],)
    return out

# ---- Putting frames into cells ----
def scale_for(dog):
    """How much to shrink this dog's side frames, and its front/back frames, to its size vs Harley."""
    d = DOGS[dog]
    side_h = bbox(read(os.path.join(ND, d['side']))[2])
    side_h = side_h[3] - side_h[1] + 1
    k_side = min(1.0, d['rel'] * HARLEY_SIDE_H / side_h)
    front = read(os.path.join(ND, d['src'], 'dirs', 'out_01.png'))[2]
    fb = bbox(front)
    k_front = min(1.0, d['rel'] * HARLEY_FRONT_H / (fb[3] - fb[1] + 1))
    return k_side, k_front

GROUND = {}   # id(first kept frame) -> the ground line of its strip (from the untrimmed first frame)
def place(frames, k, cell):
    """Shrinks the frames by k, then puts them in cells, centred, with the feet on the foot line:
    the strip's ground (where the dog stood in its first frame, before any trimming), so a dog lying
    down or rolling over stays on the floor (every frame moved by the same amount)."""
    CW, CH = cell
    ground = GROUND.get(id(frames[0]))
    frames = [shrink(f, k) if k < 0.999 else f for f in frames]
    foot = round((ground + 1) * k) - 1 if ground is not None else bbox(frames[0])[3]
    dy = (CH - 4) - foot
    out = []
    for f in frames:
        H, W = len(f), len(f[0])
        dx = (CW - W) // 2
        cellpx = [[(0, 0, 0, 0)] * CW for _ in range(CH)]
        for y in range(H):
            for x in range(W):
                if f[y][x][3] and 0 <= y + dy < CH and 0 <= x + dx < CW:
                    cellpx[y + dy][x + dx] = f[y][x]
        out.append(cellpx)
    return out

def bandage(f):
    out = [list(r) for r in f]
    x0, y0, x1, y1 = bbox(f)
    grey, mid, white = hexc('#7a7468') + (255,), hexc('#dcd6ca') + (255,), (255, 255, 255, 255)
    s = (x1 - x0) / 30
    def band(xa, xb, ya, yb):
        for y in range(ya, yb + 1):
            for x in range(xa, xb + 1):
                if f[y][x][3]:
                    edge = any(not (0 <= x + ax < len(f[0]) and 0 <= y + ay < len(f)) or not f[y + ay][x + ax][3]
                               for ax, ay in ((1, 0), (-1, 0), (0, 1), (0, -1)))
                    out[y][x] = grey if edge or y == yb else white if y == ya else mid
    band(x0, x1, y0 + round(3 * s), y0 + round(5 * s))
    band(x0 + round(4 * s), x0 + round(11 * s), y1 - round(6 * s), y1 - 1)
    out[y0 + round(4 * s)][(x0 + x1) // 2] = hexc('#e05a6a') + (255,)
    return out

def rows_for(dog, coat=False):
    """[(view, anim, frames)] for one dog, in cells, in the same order as Harley's LAYOUT (so the
    game finds the same animations), plus the snake/stick/shoe toys made from tug and shake."""
    from build_dog_sheets import toy_to_snake, toy_to, STICK_PX, SHOE_PX, LAYOUT
    d = DOGS[dog]
    src, cell = d['src'], d['cell']
    k_side, k_front = scale_for(dog)
    trim = TRIM.get(src, {})
    def side(name):
        name = USE_INSTEAD.get(src, {}).get(name, name)
        if not coat and name in SEQ.get(src, {}):
            fr, g = mixed(src, SEQ[src][name])
            out = [clean_specks(f, 25) for f in fr]
            GROUND[id(out[0])] = g
            return out
        cf = 'coat_' + name
        prefer = PREFER.get(src, {})
        folder = name
        if coat and os.path.isdir(os.path.join(ND, src, prefer.get(cf, cf))):
            folder = prefer.get(cf, cf)
        elif not coat or not os.path.isdir(os.path.join(ND, src, cf)):
            folder = prefer.get(name, name)
        fr = strip_frames(src, folder, FRAMES.get(name.replace('coat_', ''), 8))
        # trims: by strip folder; the original strips (and the first raincoat ones) share the move's trim
        own = TRIM_DIR.get(src, {})
        t = own[folder] if folder in own else trim.get(name, 0) if folder in (name, cf) and folder in OLD_STRIPS else 0
        a, b = t if isinstance(t, tuple) else (t, len(fr))
        out = [clean_specks(f, 25, only_biggest=name == 'carry') for f in fr[a:b]]
        out = drop_repeats(out)
        GROUND[id(out[0])] = bbox(fr[0])[3]
        return out
    S = {}
    S['idle'] = still(os.path.join(src, 'coatE', 'out_00.png')) if coat else still(d['side'])
    for name in ('run', 'sprint', 'sniff', 'nervous', 'squat', 'sitDown', 'happy', 'slow', 'tug', 'shake',
                 'dig', 'carry', 'roll', 'stand', 'shakeWet', 'woof', 'drink'):
        S[name] = side(name)
    S['sleep'] = still(os.path.join(src, 'sleep', 'out_00.png'))
    S['shakeSnake'] = [toy_to_snake(f) for f in S['tug']]
    S['shakeStick'] = [toy_to(f, STICK_PX) for f in S['shake']]
    S['shakeShoe'] = [toy_to(f, SHOE_PX) for f in S['shake']]
    for a, b in (('shakeSnake', 'tug'), ('shakeStick', 'shake'), ('shakeShoe', 'shake')):
        GROUND[id(S[a][0])] = GROUND.get(id(S[b][0]))
    dirs = os.path.join(src, 'coatDirs' if coat else 'dirs')
    walk = lambda w: [clean_specks(f) for f in strip_frames(src, ('coat_' if coat else '') + w)]
    V = {('down', 'idle'): still(os.path.join(dirs, 'out_01.png')), ('down', 'run'): walk('walkS'),
         ('up', 'idle'): still(os.path.join(dirs, 'out_06.png')), ('up', 'run'): walk('walkN')}
    plain_front = still(os.path.join(src, 'dirs', 'out_01.png'))
    rows = []
    for view, name, _ in LAYOUT:
        if view == 'side':
            fr = S[name]
        elif name == 'bandaged':
            fr = plain_front
        else:
            fr = V[(view, name)]
        if d.get('paint') == 'whiskey':
            g = GROUND.get(id(fr[0]))
            fr = [paint_whiskey(f, view) for f in fr]
            if g is not None:
                GROUND[id(fr[0])] = g
        fr = place(fr, k_side if view == 'side' else k_front, cell)
        if name == 'bandaged':
            fr = [bandage(fr[0])]
        rows.append((view, name, fr))
    return rows

def sheet(dog, coat=False):
    """Packs one dog's rows into a sheet PNG and returns (data URL, row list for the game)."""
    import base64
    rows = rows_for(dog, coat)
    CW, CH = DOGS[dog]['cell']
    cols = max(len(fr) for _, _, fr in rows)
    px = [[(0, 0, 0, 0)] * (cols * CW) for _ in range(len(rows) * CH)]
    for ri, (_, _, fr) in enumerate(rows):
        for ci, f in enumerate(fr):
            for y in range(CH):
                px[ri * CH + y][ci * CW:(ci + 1) * CW] = [(p[0], p[1], p[2], 255) if p[3] == 254 else p for p in f[y]]
    path = os.path.join(HERE, f'sheet_{dog}{"_coat" if coat else ""}.png')
    write(path, px)
    url = 'data:image/png;base64,' + base64.b64encode(open(path, 'rb').read()).decode()
    return url, [{'view': v, 'anim': n, 'frames': len(fr)} for v, n, fr in rows]

def ready(dog):
    """True once every strip the dog needs is on disk (so a half-made dog isn't packed)."""
    src = DOGS[dog]['src']
    need = ['dirs', 'sleep', 'walkS', 'walkN', 'run', 'sprint', 'sniff', 'nervous', 'squat', 'sitDown', 'happy',
            'slow', 'tug', 'shake', 'dig', 'carry', 'roll', 'stand', 'shakeWet', 'woof', 'drink']
    return all(os.path.isdir(os.path.join(ND, src, n)) for n in need)

def build_all():
    """{dog: {'plain': url, 'coat': url?}}, {dog: {'plain': rows, 'coat': rows?}}, {dog: {w, h}}"""
    data, rows, cells = {}, {}, {}
    for dog, d in DOGS.items():
        if not ready(dog):
            print('not ready yet:', dog)
            continue
        url, r = sheet(dog)
        data[dog], rows[dog] = {'plain': url}, {'plain': r}
        coat_parts = ('coatE', 'coatDirs', 'coat_run', 'coat_sprint', 'coat_squat', 'coat_walkS', 'coat_walkN')
        if d['coat'] and all(os.path.isdir(os.path.join(ND, d['src'], c)) for c in coat_parts):
            url, r = sheet(dog, True)
            data[dog]['coat'], rows[dog]['coat'] = url, r
        cells[dog] = {'w': d['cell'][0], 'h': d['cell'][1]}
        print('packed', dog)
    return data, rows, cells
