# Lays out the whole Puck the Duck board (world units: 128 wide; drawn 2x zoomed in the game) and writes ../PuckTheDuck/board.h,
# plus segs.bin and dots.bin (the ramps and candy spots, which go on the FX chip). Also saves a preview to /tmp/board.png.
import os
ART_DIR = os.path.dirname(os.path.abspath(__file__))
from PIL import Image, ImageDraw
BH = 840
segs = []   # (x1,y1,x2,y2,type) 0 ramp/wall, 1 slingshot, 2 pad, 3 ramp lip (JUMP!), 4 post
def poly(pts, t=0, lip=True):
    for i in range(len(pts) - 1):
        segs.append((*pts[i], *pts[i + 1], 3 if (lip and i == len(pts) - 2) else t))
def mirror(pts): return [(127 - x, y) for x, y in pts]
def J(x0, y0, slope, drop, side, r=15):   # a skate-ramp J: a steep slope (with boosters) into a smooth curve that launches it up
    import math
    phi = math.atan2(drop, slope)
    S = (x0 + slope, y0 + drop)
    t0 = math.pi / 2 + phi; C = (S[0] - r * math.cos(t0), S[1] - r * math.sin(t0))
    pts = [(x0, y0), S]
    for k in range(1, 7):
        t = t0 + (math.radians(45) - t0) * k / 6
        pts.append((C[0] + r * math.cos(t), C[1] + r * math.sin(t)))
    pts = [(round(x), round(y)) for x, y in pts]
    if side: pts = mirror(pts)
    for i in range(len(pts) - 1):
        segs.append((*pts[i], *pts[i + 1], (10 if side else 3) if i == len(pts) - 2 else (9 if side else 8)))
tris = []
pegs, bumps, spins, rings, bars, boxes, fans, gates = [], [], [], [], [], [], [], []
slides = []   # (y, centre x, how far each way, speed): bars that slide left and right on invisible rails
def pegrows(y0, rows, x0=8, step=16, skip=()):
    for r in range(rows):
        for c in range(8):
            x = x0 + c * step + (8 if r % 2 else 0)
            if 6 < x < 121 and (r, c) not in skip: pegs.append((x, y0 + r * 14))
def tri(cx, cy, s):               # a bouncy triangle, point up (splits the puck left or right)
    tris.append((cx, cy, s))
def gaterow(y, spec, posts=True):  # spec: list of (x1, x2, pts); posts at both ends
    for x1, x2, p in spec:
        gates.append((x1, x2, y, p))
        if posts:
            for x in (x1, x2): segs.append((x, y - 7, x, y + 5, 4))
# ---- 1: warm-up pegs, then a slider
pegrows(40, 2)
slides.append((80, 64, 38, 35))
# ---- 2: gaps worth points
bumps += [(64, 114), (22, 113)]
gaterow(136, [(18, 30, 100), (44, 56, 250), (71, 83, 250), (97, 109, 100)])
for x in (30, 64, 98): tri(x, 154, 6)
# ---- 3: slingshots
segs += [(4, 158, 18, 178, 1), (123, 158, 109, 178, 1)]
bumps += [(50, 166), (78, 166)]
tri(64, 262, 0) if False else None
bumps += [(40, 216), (88, 216)]
spins += [(20, 240), (108, 238)]
spins += [(64, 234)]
# ---- 4: long zigzag ramps (it rolls back and forth)
bumps += [(40, 268), (88, 268)]; spins += [(64, 284)]
for x in (20, 108): tri(x, 290, 6)
poly([(123, 300), (31, 322)], 0, False)
tri(40, 348, 8); tri(88, 348, 8); tri(64, 366, 6)
bumps += [(112, 350), (16, 372)]
slides.append((326, 95, 12, 42))
bumps += [(64, 388), (28, 412), (100, 412)]; tri(64, 410, 6)
# ---- 5: bounce pads and a peg field with the golden peg
pegrows(432, 1)
bumps += [(32, 444), (96, 444)]
gaterow(462, [(14, 26, 50), (36, 48, 100), (58, 70, 200), (80, 92, 100), (102, 114, 50)])
for x in (24, 64, 104): tri(x, 482, 7)
# ---- 6: a slider, mystery boxes
bumps += [(46, 532)]; tri(84, 486, 6)
boxes += [(98, 498)]
slides.append((509, 38, 18, 50))
spins += [(64, 540)]
gaterow(560, [(40, 52, 500), (75, 87, 500)])
spins += [(30, 580), (98, 580)]
bumps += [(14, 612), (113, 612)]; tri(42, 624, 6); tri(86, 624, 6)
# ---- 7: fans and slingshots
boxes += [(24, 640), (103, 640)]
tri(64, 600, 8); tri(64, 662, 7)
bumps += [(64, 632)]
# ---- 8: short zigzags into bumpers and spinners
bumps += [(36, 730), (92, 730), (64, 748)]
spins += [(20, 760), (107, 760)]
# ---- 9: last pegs, then the prize slots at the bottom
pegrows(780, 1)
# ---- 10 (new): the tunnels: roll in along the wall, shoot out the other end
bumps += [(64, 808)]; tri(40, 800, 6); tri(88, 800, 6)
for side in (0, 1):
    m = (lambda p: p) if side == 0 else (lambda p: (127 - p[0], p[1]))
    segs.append((*m((4, 812)), *m((54, 842)), 0))       # the floor of the tunnel
    segs.append((*m((16, 804)), *m((54, 827)), 0))      # its roof
gaterow(852, [(46, 60, 250), (67, 81, 250)], posts=False)
# ---- 11 (new): five chutes to fall through, worth points at the bottom
for x in (14, 34, 54, 74, 94, 114): segs.append((x, 872, x, 902, 4))
gaterow(902, [(14, 34, 100), (34, 54, 250), (54, 74, 500), (74, 94, 250), (94, 114, 100)], posts=False)
# ---- 12 (new): a last bumper pair and a wheel, then pegs
bumps += [(30, 926), (98, 926)]; spins += [(64, 940)]
pegrows(962, 1)
SLOT_Y = 984
# spring pads: land on one and it springs the duck high back up the board (twice each per drop)
pads = [(64, 192), (106, 380), (106, 532), (22, 796 + 56), (106, 796 + 56)]   # (the last two are written before the squeeze below)
segs += [(x - 8, y, x + 8, y, 2) for x, y in pads]
# squeeze out the gap left by the removed zigzags (everything from y 700 down moves up 56)
TALL = 1.3                       # the board stretched 30% taller below the drop stage: more room, a longer fall (everything keeps its size)
def sh(y):
    y = y - 56 if y >= 700 else y
    return int(round(30 + (y - 30) * TALL)) if y > 30 else y
def shseg(a, b, c, d, t):         # a ramp, post or slingshot moves down as one piece (it keeps its shape)
    m = (b + d) / 2; dy = sh(int(round(m))) - int(round(m)); return (a, b + dy, c, d + dy, t)
segs = [shseg(*sg) for sg in segs]
tris = [(x, sh(y), z) for x, y, z in tris]
pegs = [(x, sh(y)) for x, y in pegs]; bumps = [(x, sh(y)) for x, y in bumps]; spins = [(x, sh(y)) for x, y in spins]
rings = [sh(y) for y in rings]; slides = [(sh(y), x, a, w) for y, x, a, w in slides]; boxes = [(x, sh(y)) for x, y in boxes]; gates = [(a, b, sh(y), p) for a, b, y, p in gates]
SLOT_Y = sh(SLOT_Y); BH = SLOT_Y + 34
# ---- spacing: every obstacle keeps a puck-wide gap (MIN) from everything else, so the puck can never get wedged or trapped
import math
MIN = 10
def pts_line(x1, y1, x2, y2):
    L = max(1, math.hypot(x2 - x1, y2 - y1)); n = int(L) + 1
    return [(x1 + (x2 - x1) * k / n, y1 + (y2 - y1) * k / n) for k in range(n + 1)]
def shape(kind, o):
    if kind == 'bump': return [(o[0], o[1])], 6.5
    if kind == 'spin': return [(o[0], o[1])], 7.5
    if kind == 'peg': return [(o[0], o[1])], 1.5
    if kind == 'tri':
        x, y, s_ = o; a, b, c = (x, y - s_), (x + s_, y + s_ * 0.8), (x - s_, y + s_ * 0.8)
        return pts_line(*a, *b) + pts_line(*b, *c) + pts_line(*c, *a), 1.5
    if kind == 'box': x, y = o; return pts_line(x - 11, y - 4, x + 11, y - 4) + pts_line(x - 11, y + 4, x + 11, y + 4), 0
def gapd(A, B):
    (pa, ra), (pb, rb) = A, B
    return min(math.hypot(p[0] - q[0], p[1] - q[1]) for p in pa for q in pb) - ra - rb
fixed = [(pts_line(x1, y1, x2, y2), 1.5) for x1, y1, x2, y2, t in segs]
fixed += [(pts_line(x1, y, x2, y), 0) for x1, x2, y, p in gates]
fixed += [(pts_line(13, y - 9, 115, y - 9) + pts_line(13, y + 9, 115, y + 9), 0) for y in rings]
fixed += [(pts_line(1, SLOT_Y - 2, 126, SLOT_Y - 2), 0)]
fixed += [(pts_line(x - a - 7, y, x + a + 7, y), 2.5) for y, x, a, w in slides]   # (everywhere a slider can be)
movers = [('bump', o) for o in bumps] + [('spin', o) for o in spins] + [('tri', o) for o in tris] + [('box', o) for o in boxes] + [('peg', o) for o in pegs]
placed = []
def ok(kind, o):
    sh_ = shape(kind, o); pts = sh_[0]
    if min(p[0] for p in pts) - sh_[1] < 3 + 7 or max(p[0] for p in pts) + sh_[1] > 124 - 7: return False   # walls
    cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts)
    for F in fixed + [shape(k, q) for k, q in placed]:
        if abs(F[0][0][1] - cy) > 80 and abs(F[0][-1][1] - cy) > 80 and all(abs(p[1] - cy) > 40 for p in F[0][::4]): continue
        if gapd(sh_, F) < MIN: return False
    return True
moved = removed = 0
for kind, o in movers:
    if ok(kind, o): placed.append((kind, o)); continue
    found = None
    if kind != 'peg':
        for r in range(2, 17, 2):
            for dx, dy in [(r, 0), (-r, 0), (0, -r), (0, r), (r, -r), (-r, -r), (r, r), (-r, r)]:
                q = (o[0] + dx, o[1] + dy) + tuple(o[2:])
                if ok(kind, q): found = q; break
            if found: break
    if found: placed.append((kind, found)); moved += 1
    else: removed += 1
bumps = [o for k, o in placed if k == 'bump']; spins = [o for k, o in placed if k == 'spin']; tris = [o for k, o in placed if k == 'tri']
boxes = [o for k, o in placed if k == 'box']; pegs = [o for k, o in placed if k == 'peg']
print('spacing: moved', moved, 'removed', removed)
# rounded nubs on both walls, so the duck can't slide straight down a wall (only where there's room around them)
nubs = []
for side, x in ((0, 3), (1, 124)):
    y = 44 + side * 29
    while y < SLOT_Y - 24:
        sh_ = ([(x, y)], 4.0)
        if all(gapd(sh_, F) >= MIN for F in fixed + [shape(k, q) for k, q in placed] if any(abs(p[1] - y) < 40 for p in F[0][::2])):
            nubs.append((x, y)); fixed.append(sh_); y += 57
        else: y += 4
nubs.sort(key=lambda n: n[1])
print(len(nubs), 'wall nubs')
# candies worth 100, scattered over the whole board in open space (each drop shows a random selection of them)
import random
rng = random.Random(7); dots = []
def clear_of_all(x, y):
    sh_ = ([(x, y)], 2.0)
    for F in fixed + [shape(k, q) for k, q in placed]:
        if all(abs(p[1] - y) > 14 for p in F[0][::3]) and abs(F[0][0][1] - y) > 60: continue
        if gapd(sh_, F) < 5: return False
    return all(math.hypot(x - a, y - b) > 14 for a, b in dots)
tries = 0
# candies in a row along the long ramps and the tunnel floors, to pick up as he slides down them
for x1, y1, x2, y2, t in segs:
    L = math.hypot(x2 - x1, y2 - y1)
    if t != 0 or L < 50: continue                          # (only the long ones: the tunnel roofs are shorter)
    nx, ny = (y2 - y1) / L, -(x2 - x1) / L                 # the side facing up
    if ny > 0: nx, ny = -nx, -ny
    k = 8
    while k < L - 6:
        dots.append((round(x1 + (x2 - x1) * k / L + nx * 5), round(y1 + (y2 - y1) * k / L + ny * 5))); k += 10
NRAMP = len(dots)
while len(dots) < 48 + NRAMP and tries < 20000:
    tries += 1; x = rng.randint(12, 115); y = rng.randint(34, SLOT_Y - 14)
    if clear_of_all(x, y): dots.append((x, y))
# (the ramp rows stay first: they always show; the rest are a random 3 in 4 each drop)
# preview (1x)
im = Image.new('L', (128, BH), 0); d = ImageDraw.Draw(im)
d.line([(2, 0), (2, BH)], 255); d.line([(125, 0), (125, BH)], 255)
for x1, y1, x2, y2, t in segs: d.line([(x1, y1), (x2, y2)], 255 if t != 1 else 180, 2 if t in (0, 3) else 1)
for x, y in pegs: d.ellipse([x - 1, y - 1, x + 1, y + 1], 255)
for x, y in bumps: d.ellipse([x - 6, y - 6, x + 6, y + 6], outline=255)
for x, y in spins: d.ellipse([x - 7, y - 7, x + 7, y + 7], outline=140)
for y in rings: d.ellipse([56, y - 8, 72, y + 8], outline=100)
for y, x, a, w in slides: d.line([(x - a - 7, y), (x + a + 7, y)], 200, 3)
for y in bars: d.rectangle([52, y, 76, y + 3], 120)
for x, y in boxes: d.rectangle([x - 6, y - 5, x + 6, y + 5], 200)
for y0, y1 in fans: d.rectangle([3, y0, 6, y1], 90); d.rectangle([121, y0, 124, y1], 90)
for x1, x2, y, p in gates: d.line([(x1, y), (x2, y)], 60)
for x, y in nubs: d.ellipse([x - 4, y - 4, x + 4, y + 4], 255)
for i in range(1, 9): d.line([(1 + i * 14, SLOT_Y), (1 + i * 14, BH)], 255)
im.resize((256, BH * 2), Image.NEAREST).save('/tmp/board.png')
# split preview into 3 columns for viewing
cols = 3; h = (BH * 2 + cols - 1) // cols
big = Image.open('/tmp/board.png'); P = Image.new('L', (cols * 270, h), 60)
for c in range(cols): P.paste(big.crop((0, c * h, 256, (c + 1) * h)), (c * 270, 0))
P.save('/tmp/board3.png')
# header
def arr(name, typ, rows): return 'const %s %s[] PROGMEM = {%s};\n#define N_%s %d\n' % (typ, name, ', '.join('{' + ','.join(map(str, r)) + '}' for r in rows), name, len(rows))
import struct
with open('../PuckTheDuck/board.h', 'w') as f:
    f.write('// generated by art/board.py\n#define BH %d\n#define SLOT_Y %d\n' % (BH, SLOT_Y))
    f.write('struct Seg { int16_t x1, y1, x2, y2; uint8_t t; };\nstruct P2 { int16_t x, y; };\nstruct Gate { int16_t x1, x2, y, pts; };\nstruct Tri { int16_t x, y; uint8_t s; };\n')
    f.write('Seg SEGS[%d];   // the ramps, posts and slingshots: kept on the FX chip, copied into RAM at start\n#define N_SEGS %d\n' % (len(segs), len(segs)))
    open(os.path.join(ART_DIR, 'segs.bin'), 'wb').write(b''.join(struct.pack('<hhhhB', *sg) for sg in segs))
    f.write(arr('PEGS', 'P2', pegs + nubs) + '#define N_FIELD %d   // (the pegs in the field; after them come the nubs on the walls)\n' % len(pegs)); f.write('P2 BUMPS[%d];   // the pop bumpers: kept on the FX chip, copied into RAM at start\n#define N_BUMPS %d\n' % (len(bumps), len(bumps))); open(os.path.join(ART_DIR, 'bumps.bin'), 'wb').write(b''.join(struct.pack('<hh', *b) for b in bumps)); f.write(arr('SPINS', 'P2', spins))
    f.write(arr('TRIS', 'Tri', tris))
    f.write('P2 DOTS[%d];   // the candies: kept on the FX chip, copied into RAM at start\n#define N_DOTS %d\n' % (len(dots), len(dots)))
    f.write('#define N_RAMPDOTS %d   // (the first ones: the rows along the ramps)\n' % NRAMP)
    open(os.path.join(ART_DIR, 'dots.bin'), 'wb').write(b''.join(struct.pack('<hh', *d) for d in dots))
    f.write(arr('BOXES', 'P2', boxes)); f.write(arr('GATES', 'Gate', gates))
    f.write('struct Slide { int16_t y, x, a, w; };\n' + arr('SLIDES', 'Slide', slides))
print(len(segs), 'segs', len(pegs), 'pegs', len(dots), 'candies')
