# Puck the Duck: the title screen (3 frames), the sound screen's words and the 3D die, drawn at 8x and reduced to 1-bit.
# Uses puck.npy / puck_frames.npy from puck.py (and the Noto Sans CJK Black font). Writes duckart.pkl for fxpack.py and previews to /tmp.
import numpy as np, pickle, math
from PIL import Image, ImageDraw, ImageFont
S = 8
def reduce(im, w, h, t=0.5):
    a = np.asarray(im.resize((w, h), Image.BOX), dtype=np.float32) / 255
    return a > t
def text_mask(txt, size, w):
    f = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', size * S)
    box = f.getbbox(txt); tw, th = box[2] - box[0], box[3] - box[1]
    im = Image.new('L', (tw + 2 * S, th + 2 * S), 0); ImageDraw.Draw(im).text((S - box[0], S - box[1]), txt, 255, font=f, stroke_width=S // 4, stroke_fill=255)
    a = reduce(im, max(1, im.width // S), max(1, im.height // S))
    return a
def title(f=0):
    scr = np.zeros((64, 128), bool)
    pw, ps = np.load('puck_frames.npy')[f]; scr[2:62, 2:56] |= pw[:, 2:]     # (moved over, so all of him shows, waving wing and all)
    def put(a, x, y):
        big = np.zeros((80, 140), bool); big[y + 8:y + 8 + a.shape[0], x:x + a.shape[1]] = a; m = big[8:72, :128]
        sh = np.zeros_like(m); sh[2:, 2:] = m[:-2, :-2]                                      # a dotted drop shadow, down-right
        dil = m.copy()
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1): dil |= np.roll(np.roll(m, dy, 0), dx, 1)
        yy, xx = np.mgrid[0:64, 0:128]; scr[:] |= sh & ((xx + yy) % 2 == 0) & ~dil      # (a black edge keeps letters crisp)
        scr[:] |= m
    p = text_mask('PUCK', 20, 0); t = text_mask('THE', 9, 0); dk = text_mask('DUCK', 20, 0)
    cx = 89
    put(p, cx - p.shape[1] // 2, 1); put(t, cx - t.shape[1] // 2, 20); put(dk, cx - dk.shape[1] // 2, 28)
    BEST = [(31,21,10),(31,21,17),(23,21,29),(1,31,1)]                 # 'BEST' in tiny letters; the score goes after it
    for n, g in enumerate(BEST):
        for i, col in enumerate(g):
            for j in range(5):
                if col >> j & 1: scr[48 + j, 67 + n * 4 + i] = True
    return scr
def die(face, tilt=0, N=40):
    """a 3D die NxN: front face shows `face` (big, clean pips); tilt 0 = upright, 1..3 = tumbling poses"""
    W = N * S; im = Image.new('L', (W, W), 0); ink = Image.new('L', (W, W), 0)
    d = ImageDraw.Draw(im); k = ImageDraw.Draw(ink)
    c = (N / 2 * S, (N / 2 + 1) * S); r = (N / 2 - 3) * S; a0 = math.radians([0, 20, 45, 70][tilt]); dd = 7 * S
    def rot(x, y): return (c[0] + x * math.cos(a0) - y * math.sin(a0), c[1] + x * math.sin(a0) + y * math.cos(a0))
    front = [rot(-r, -r + dd), rot(r - dd, -r + dd), rot(r - dd, r), rot(-r, r)]
    top = [rot(-r, -r + dd), rot(-r + dd, -r), rot(r, -r), rot(r - dd, -r + dd)]
    side = [rot(r - dd, -r + dd), rot(r, -r), rot(r, r - dd), rot(r - dd, r)]
    for poly in (top, side, front): d.polygon(poly, 255)
    for poly in (top, side, front): k.line(poly + [poly[0]], 255, width=int(1.2 * S))
    PIPS = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
            5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}
    fx, fy = -dd / 2, dd / 2; sp = (2 * r - dd) / 3.6
    for px, py in PIPS[face]:
        x, y = rot(fx + px * sp, fy + py * sp); k.ellipse([x - 2.6 * S, y - 2.6 * S, x + 2.6 * S, y + 2.6 * S], 255)
    s = reduce(im, N, N, 0.4); i = reduce(ink, N, N, 0.3)
    sideim = Image.new('L', (W, W), 0); ImageDraw.Draw(sideim).polygon(side, 255); sm = reduce(sideim, N, N)
    topim = Image.new('L', (W, W), 0); ImageDraw.Draw(topim).polygon(top, 255); tm = reduce(topim, N, N)
    yy, xx = np.mgrid[0:N, 0:N]; shade = (sm & ((xx + yy) % 2 == 0)) | (tm & (xx % 3 == 0) & (yy % 2 == 0))
    return s & ~i & ~shade, s | i
def sound_art():
    """the sound screen's words in the logo font: SOUND, ON, OFF (76x64, for the right side). Returns art and option boxes."""
    scr = np.zeros((64, 76), bool); boxes = []
    def put(a, cx, y, shadow=True):
        h, w = a.shape; x = cx - w // 2
        if shadow:
            m = np.zeros_like(scr); m[y:y + h, x:x + w] = a
            sh = np.zeros_like(m); sh[2:, 2:] = m[:-2, :-2]
            dil = m.copy()
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1): dil |= np.roll(np.roll(m, dy, 0), dx, 1)
            yy, xx = np.mgrid[0:64, 0:76]; scr[:] |= sh & ((xx + yy) % 2 == 0) & ~dil
        scr[y:y + h, x:x + w] |= a
        return (x, y, w, h)
    put(text_mask('SOUND', 15, 0), 38, 1)
    boxes.append(put(text_mask('ON', 12, 0), 38, 25, False)); boxes.append(put(text_mask('OFF', 12, 0), 38, 44, False))
    return scr, boxes
if __name__ == '__main__':
    t = title(); dk = tuple(np.load('puck.npy')); dks = tuple(np.load('puck_shut.npy')); wig = [tuple(f) for f in np.load('puck_wig.npy')]
    dies = [die(f) for f in range(1, 7)] + [die(f, tl) for f, tl in ((2, 1), (5, 2), (3, 3))]
    snd, sb = sound_art()
    pickle.dump({'titles': [title(f) for f in range(4)], 'title': t, 'duck': dk, 'duck_shut': dks, 'duck_wig': wig, 'die': dies, 'sound': snd, 'soundboxes': sb}, open('duckart.pkl', 'wb'))
    def show(a, name, z=4):
        Image.fromarray((a * 255).astype(np.uint8)).resize((a.shape[1] * z, a.shape[0] * z), Image.NEAREST).save(name)
    show(snd, '/tmp/sound.png', 4); show(t, '/tmp/title.png'); show(dk[0], '/tmp/duck48.png', 6)
    row = np.zeros((40, 9 * 42), bool)
    for n, (w, s_) in enumerate(dies): row[:, n * 42:n * 42 + 40] = w
    show(row, '/tmp/dice.png', 3)
