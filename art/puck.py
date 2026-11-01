# Puck the Duck, front-facing character sprite (48x60): white with black ink details. Saves puck.npy (white, solid).
import numpy as np
from PIL import Image, ImageDraw
S = 8; W, H = 48, 60
import math
def E(c, rx, ry): return [(c[0] - rx) * S, (c[1] - ry) * S, (c[0] + rx) * S, (c[1] + ry) * S]
LW = int(1.3 * S)
def red(im, t): return np.asarray(im.resize((W, H), Image.BOX), np.float32) / 255 > t
def make(wing=0, blink=False):
  sol = Image.new('L', (W * S, H * S), 0); d = ImageDraw.Draw(sol)
  ink = Image.new('L', (W * S, H * S), 0); k = ImageDraw.Draw(ink)
  def rotw(p):   # the waving wing turns about his shoulder
    a = math.radians(wing); cx, cy = 12 * S, 46 * S; x, y = p[0] - cx, p[1] - cy
    return (cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a))
  # --- silhouette
  d.ellipse(E((24, 51), 15, 11), 255)                      # body
  d.ellipse(E((24, 22), 19, 17), 255)                      # head
  d.polygon([(18*S, 8*S), (15*S, 0), (21*S, 5*S), (24*S, -1*S), (27*S, 5*S), (33*S, 0), (30*S, 8*S)], 255)   # feather tuft
  d.ellipse(E((24, 31), 15, 7), 255)                       # bill
  d.polygon([rotw(p) for p in [(6*S, 50*S), (0, 40*S), (1*S, 33*S), (5*S, 31*S), (9*S, 36*S), (13*S, 46*S)]], 255)   # waving wing (left)
  d.ellipse(E((41, 50), 5, 8), 255)                        # wing (right, at his side)
  # --- ink: outlines between parts and the face
  k.arc(E((24, 22), 19, 17), 20, 160, 255, width=LW)       # chin line where head meets body
  if blink: k.arc(E((17, 17), 6, 5), 20, 160, 255, width=LW); k.arc(E((31, 17), 6, 5), 20, 160, 255, width=LW)   # eyes shut (a happy blink)
  else:
    k.ellipse(E((17, 17), 6, 8), outline=255, width=LW)      # eyes
    k.ellipse(E((31, 17), 6, 8), outline=255, width=LW)
    k.ellipse(E((18.5, 19), 3, 4.5), 255); k.ellipse(E((29.5, 19), 3, 4.5), 255)   # pupils (looking at you)
  k.arc(E((16, 9), 5, 3), 200, 330, 255, width=LW)         # cheeky eyebrows
  k.arc(E((32, 9), 5, 3), 210, 340, 255, width=LW)
  k.ellipse(E((24, 31), 15, 7), outline=255, width=LW)     # the bill
  k.chord(E((24, 31), 11, 5.5), 15, 165, 255)              # big open grin
  k.ellipse(E((20, 28), 1, 0.8), 255); k.ellipse(E((28, 28), 1, 0.8), 255)   # nostrils
  k.polygon([(17 * S, 40 * S), (24 * S, 43 * S), (17 * S, 46 * S)], 255)     # bow tie
  k.polygon([(31 * S, 40 * S), (24 * S, 43 * S), (31 * S, 46 * S)], 255)
  k.line([rotw((3*S, 35*S)), rotw((8*S, 44*S))], 255, width=LW); k.line([rotw((1*S, 39*S)), rotw((5*S, 45*S))], 255, width=LW)   # wing feathers
  k.arc(E((41, 50), 5, 8), 100, 260, 255, width=LW)
  k.arc(E((24, 51), 15, 11), 195, 345, 255, width=LW)      # where his neck meets his body
  k.line([(21*S, 1*S), (21*S, 5*S)], 255, width=S); k.line([(27*S, 1*S), (27*S, 5*S)], 255, width=S)   # between the feathers
  s_ = red(sol, 0.5); i = red(ink, 0.33)
  white = s_ & ~i
  if not blink: white[17:19, 16:18] = True; white[17:19, 28:30] = True     # the shine in his eyes
  return np.stack([white, s_])
frames = [make(0), make(28), make(0, True)]          # wing up, wing waved out, a blink
np.save('puck.npy', frames[0]); np.save('puck_frames.npy', np.stack(frames))
white, s = frames[1]
Image.fromarray((np.where(s, np.where(white, 255, 0), 70)).astype(np.uint8)).resize((W * 6, H * 6), Image.NEAREST).save('/tmp/puck.png')
