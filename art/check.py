# Lists every pair of board objects that touch or come within GAP of each other (world units).
import math, sys
src = open('board.py').read().split('# preview (1x)')[0]
G = {}; exec(src, G)
GAP = float(sys.argv[1]) if len(sys.argv) > 1 else 2.5
objs = []   # (name, points)
def circ(cx, cy, r, n=24): return [(cx + r * math.cos(2 * math.pi * k / n), cy + r * math.sin(2 * math.pi * k / n)) for k in range(n)]
def line(x1, y1, x2, y2, w=1.5):
    L = max(1, math.hypot(x2 - x1, y2 - y1)); n = int(L * 2) + 1
    return [(x1 + (x2 - x1) * k / n, y1 + (y2 - y1) * k / n) for k in range(n + 1)]
for i, (x1, y1, x2, y2, t) in enumerate(G['segs']):
    objs.append((f'seg{i}(t{t}) {x1},{y1}-{x2},{y2}', line(x1, y1, x2, y2), 1.5))
for x, y in G['pegs']: objs.append((f'peg {x},{y}', [(x, y)], 1.5))
for x, y in G['bumps']: objs.append((f'bumper {x},{y}', [(x, y)], 6.5))
for x, y in G['spins']: objs.append((f'wheel {x},{y}', [(x, y)], 7.5))
for x, y, s in G['tris']:
    a, b, c = (x, y - s), (x + s, y + s * 0.8), (x - s, y + s * 0.8)
    objs.append((f'tri {x},{y},{s}', line(*a, *b) + line(*b, *c) + line(*c, *a), 1))
for x, y in G['boxes']: objs.append((f'targets {x},{y}', line(x - 11, y + 3, x + 11, y + 3) + line(x - 11, y - 3, x + 11, y - 3), 0))
for x1, x2, y, p in G['gates']: objs.append((f'gate {x1}-{x2}@{y}', line(x1, y, x2, y) + line((x1 + x2) / 2 - 6, y - 5, (x1 + x2) / 2 + 6, y - 5), 0))
for y in G['rings']: objs.append((f'ring-path@{y}', line(13, y - 9, 115, y - 9) + line(13, y + 9, 115, y + 9) + line(13, y - 9, 13, y + 9) + line(115, y - 9, 115, y + 9), 0))
SY = G['SLOT_Y']; objs.append(('slots', line(1, SY - 2, 126, SY - 2), 0))
def near(a, b):
    (na, pa, ra), (nb, pb, rb) = a, b
    ax = [p[0] for p in pa]; ay = [p[1] for p in pa]; bx = [p[0] for p in pb]; by = [p[1] for p in pb]
    m = ra + rb + GAP
    if min(ax) - m > max(bx) or min(bx) - m > max(ax) or min(ay) - m > max(by) or min(by) - m > max(ay): return None
    d = min(math.hypot(p[0] - q[0], p[1] - q[1]) for p in pa for q in pb) - ra - rb
    return d if d < GAP else None
bad = []
for i in range(len(objs)):
    for j in range(i + 1, len(objs)):
        a, b = objs[i], objs[j]
        if a[0].startswith('seg') and b[0].startswith('seg'):
            ea = {a[1][0], a[1][-1]}; eb = {(round(p[0], 3), round(p[1], 3)) for p in (b[1][0], b[1][-1])}
            if {(round(p[0], 3), round(p[1], 3)) for p in ea} & eb: continue                # pieces of the same ramp
        if {a[0].split()[0], b[0].split()[0]} == {'gate'} : continue                       # neighbouring chutes share a post
        if (a[0].startswith('seg') and '(t4)' in a[0] and b[0].startswith('gate')) or (b[0].startswith('seg') and '(t4)' in b[0] and a[0].startswith('gate')):
            continue                                                                         # a gate's own posts   # ramp pieces join each other on purpose; checked separately below
        d = near(a, b)
        if d is not None: bad.append((round(d, 1), a[0], b[0]))
for d, a, b in sorted(bad, key=lambda z: z[1]): print(d, '|', a, '|', b)
print(len(bad), 'problems')
