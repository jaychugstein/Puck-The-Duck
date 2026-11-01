# The little rubber duck that bounces down the board (white, 14x11). Writes ../PuckTheDuck/duck.h
from PIL import Image
DUCK = [
"......####....",
".....######...",
".....#.####...",
".....########.",
"......###.###.",
"##...#####....",
"###########...",
"############..",
".###########..",
"..#########...",
"....#####.....",
]
def pack(rows, ink):
    W = len(rows[0]); assert all(len(r) == W for r in rows), [len(r) for r in rows]
    pages = (len(rows) + 7) // 8; out = []
    for p in range(pages):
        for x in range(W):
            b = 0
            for j in range(8):
                y = p * 8 + j
                if y < len(rows) and rows[y][x] == ink: b |= 1 << j
            out.append(b)
    return W, len(rows), out
dw, dh, dd = pack(DUCK, '#')
# the eye and the mouth line are black holes in the white duck
with open('../PuckTheDuck/duck.h', 'w') as f:
    f.write('// the rubber duck that bounces down the board (white, 14x11), from art/duck.py\n')
    f.write('#define DUCK_W %d\n#define DUCK_H %d\nconst uint8_t DUCK[] PROGMEM = {%s};\n' % (dw, dh, ','.join(map(str, dd))))
for name, rows, bg, fg in (('duck', DUCK, 0, 255),):
    im = Image.new('L', (len(rows[0]), len(rows)), bg)
    for y, r in enumerate(rows):
        for x, c in enumerate(r):
            if c == '#': im.putpixel((x, y), fg)
    im.resize((im.width * 10, im.height * 10), Image.NEAREST).save(f'/tmp/{name}.png')
