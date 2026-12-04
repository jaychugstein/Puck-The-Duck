# Puck the Duck, front-facing character sprite (48x60): white with black ink details. Saves puck.npy (white, solid).
import numpy as np
from PIL import Image, ImageDraw
S = 8; W, H = 48, 60
import math
def E(c, rx, ry): return [(c[0] - rx) * S, (c[1] - ry) * S, (c[0] + rx) * S, (c[1] + ry) * S]
LW = int(1.3 * S)
def red(im, t): return np.asarray(im.resize((im.width // S, H), Image.BOX), np.float32) / 255 > t
class Shift:                             # draws everything OX pixels further right (room on the left for the title's waving wing)
  def __init__(s, im, ox): s.d, s.o = ImageDraw.Draw(im), ox * S
  def _m(s, xy): return [(p[0] + s.o, p[1]) for p in xy] if isinstance(xy[0], tuple) else [v + (s.o if i % 2 == 0 else 0) for i, v in enumerate(xy)]
  def __getattr__(s, n): f = getattr(s.d, n); return lambda xy, *a, **k: f(s._m(xy), *a, **k)
STYLE = 'suit'
def make(wing=0, blink=False, L=1.0, shut=False, ox=0, rest=False, style=None):
  style = style or STYLE   # rest: both wings down at his sides   # wing: its angle; L: its length; shut: mouth closed; ox: room on the left
  W = 48 + ox
  sol = Image.new('L', (W * S, H * S), 0); d = Shift(sol, ox)
  ink = Image.new('L', (W * S, H * S), 0); k = Shift(ink, ox)
  def rotw(p):   # the waving wing turns about his shoulder
    a = math.radians(wing); cx, cy = 12 * S, 46 * S; x, y = (p[0] - cx) * L, (p[1] - cy) * L
    return (cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a))
  # --- silhouette
  d.ellipse(E((24, 51), 15, 11), 255)                      # body
  d.ellipse(E((24, 22), 19, 17), 255)                      # head
  d.polygon([(18*S, 8*S), (15*S, 0), (21*S, 5*S), (24*S, -1*S), (27*S, 5*S), (33*S, 0), (30*S, 8*S)], 255)   # feather tuft
  d.ellipse(E((24, 31), 15, 7), 255)                       # bill
  if rest: d.ellipse(E((7, 50), 5, 8), 255)               # left wing down at his side, like the right one
  else: d.polygon([rotw(p) for p in [(6*S, 50*S), (0, 40*S), (1*S, 33*S), (5*S, 31*S), (9*S, 36*S), (13*S, 46*S)]], 255)   # waving wing (left)
  d.ellipse(E((41, 50), 5, 8), 255)                        # wing (right, at his side)
  # --- ink: outlines between parts and the face
  k.arc(E((24, 22), 19, 17), 22, 62, 255, width=LW); k.arc(E((24, 22), 19, 17), 118, 158, 255, width=LW)   # chin line at his sides (the bill covers the middle)
  if blink: k.arc(E((17, 17), 6, 5), 20, 160, 255, width=LW); k.arc(E((31, 17), 6, 5), 20, 160, 255, width=LW)   # eyes shut (a happy blink)
  else:
    k.ellipse(E((17, 17), 6, 8), outline=255, width=LW)      # eyes
    k.ellipse(E((31, 17), 6, 8), outline=255, width=LW)
    k.ellipse(E((18.5, 19), 3, 4.5), 255); k.ellipse(E((29.5, 19), 3, 4.5), 255)   # pupils (looking at you)
  k.arc(E((16, 9), 5, 3), 200, 330, 255, width=LW)         # cheeky eyebrows
  k.arc(E((32, 9), 5, 3), 210, 340, 255, width=LW)
  k.ellipse(E((24, 31), 15, 7), outline=255, width=LW)     # the bill
  if shut: k.arc(E((24, 30), 10, 3), 15, 165, 255, width=LW)   # mouth shut (a smile line), for talking
  else: k.chord(E((24, 31), 11, 5.5), 15, 165, 255)        # big open grin
  k.ellipse(E((20, 28), 1, 0.8), 255); k.ellipse(E((28, 28), 1, 0.8), 255)   # nostrils
  d.ellipse(E((24, 43), 13, 6), 255)                        # a short neck under the bill
  def P(*pts): return [(x * S, y * S) for x, y in pts]
  if style == 'tie':                                                          # a regular necktie with shirt collar points
    k.line(P((16, 38.5), (22, 43)), 255, width=LW); k.line(P((32, 38.5), (26, 43)), 255, width=LW)   # collar
    k.polygon(P((21.5, 39.5), (26.5, 39.5), (25.5, 43.5), (22.5, 43.5)), 255)                     # knot
    k.polygon(P((22.5, 44.5), (25.5, 44.5), (28, 55), (24, 59), (20, 55)), 255)                    # the tie
    k.line(P((22.5, 47.5), (26, 51)), 0, width=S)                                                   # a white stripe across it
  elif style == 'bow':                                                        # a big bow tie and shirt buttons
    k.polygon(P((14, 41), (22, 44.5), (22, 47.5), (14, 51)), 255); k.polygon(P((34, 41), (26, 44.5), (26, 47.5), (34, 51)), 255)
    k.rectangle(P((21.5, 43), (26.5, 49)), 255)
    for y in (54, 58): k.ellipse(E((24, y), 1.3, 1.3), 255)
  else:                                                                       # host suit: lapel lines, bow tie, buttons, pocket square
    k.line(P((17, 39.5), (22.5, 52), (24, 56)), 255, width=LW); k.line(P((31, 39.5), (25.5, 52), (24, 56)), 255, width=LW)   # lapels meeting in a V
    k.line(P((13, 43), (19, 49)), 255, width=LW); k.line(P((35, 43), (29, 49)), 255, width=LW)                                 # lapel notches
    k.polygon(P((19, 40), (23.5, 42.5), (19, 45)), 255); k.polygon(P((29, 40), (24.5, 42.5), (29, 45)), 255)                   # bow tie
    k.ellipse(E((24, 58.5), 1.2, 1.2), 255)                                                                                   # jacket button
    k.polygon(P((29.5, 52), (34, 52), (33.5, 54.5), (30, 54.5)), 255); k.polygon(P((30, 52), (31, 50), (32, 52)), 255)       # pocket square
  if rest: k.arc(E((7, 50), 5, 8), 280, 80, 255, width=LW)
  else: k.line([rotw((3*S, 35*S)), rotw((8*S, 44*S))], 255, width=LW); k.line([rotw((1*S, 39*S)), rotw((5*S, 45*S))], 255, width=LW)   # wing feathers
  k.arc(E((41, 50), 5, 8), 100, 260, 255, width=LW)
  k.arc(E((24, 51), 15, 11), 100, 260, 255, width=LW) if False else None
  k.line([(21*S, 1*S), (21*S, 5*S)], 255, width=S); k.line([(27*S, 1*S), (27*S, 5*S)], 255, width=S)   # between the feathers
  s_ = red(sol, 0.5); i = red(ink, 0.33)
  white = s_ & ~i
  if not blink: white[17:19, 16 + ox:18 + ox] = True; white[17:19, 28 + ox:30 + ox] = True     # the shine in his eyes
  return np.stack([white, s_])
frames = [make(rest=True, ox=8), make(0, L=0.9, ox=8), make(40, L=0.9, ox=8), make(blink=True, rest=True, ox=8)]   # the title: wings down, waving (two poses), and a blink
np.save('puck.npy', make(0)); np.save('puck_shut.npy', make(0, shut=True)); np.save('puck_wig.npy', np.stack([make(14), make(14, shut=True)]))   # (and his wing wiggled, for talking)
np.save('puck_frames.npy', np.stack(frames))
white, s = frames[1]
Image.fromarray((np.where(s, np.where(white, 255, 0), 70)).astype(np.uint8)).resize((s.shape[1] * 6, H * 6), Image.NEAREST).save('/tmp/puck.png')
