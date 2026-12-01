import math, random, os
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageFont

OUT = os.path.dirname(os.path.abspath(__file__))
FD = os.path.expanduser('~/.hermes/profiles/cloud/skills/creative/canvas-design/canvas-fonts/')
W, H, M = 3000, 4200, 240
random.seed(1170)

TEAL = (0, 245, 212)
MAG = (255, 43, 214)
WHITE = (255, 236, 250)

HOR = 2500            # horizon / waterline
PCX, PCY, PR = 1960, 1690, 540   # portal
SLAB = (240, 620, 1272, HOR)     # cols 1-5, hard left edge

# grid: 12 narrow columns
NC, GUT = 12, 30
CW = (W - 2 * M - (NC - 1) * GUT) / NC
COLS = [M + i * (CW + GUT) for i in range(NC)]

def font(n, s): return ImageFont.truetype(FD + n, s)

def lerp(a, b, t): return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

def blur(mask, r, f=4):
    s = mask.resize((mask.width // f, mask.height // f), Image.BILINEAR)
    s = s.filter(ImageFilter.GaussianBlur(r / f))
    return s.resize(mask.size, Image.BICUBIC)

def scale(mask, k): return mask.point(lambda v: min(255, int(v * k)))

BLACK = Image.new('RGB', (W, H), 0)
def add_light(img, color, mask, k=1.0):
    if k != 1.0: mask = scale(mask, k)
    return ImageChops.add(img, Image.composite(Image.new('RGB', (W, H), color), BLACK, mask))

def radial(w, h, gamma):
    g = Image.radial_gradient('L')
    g = g.point(lambda v: int(255 * max(0, 1 - v / 128) ** gamma))
    return g.resize((max(1, int(w)), max(1, int(h))), Image.BICUBIC)

def radial_mask(cx, cy, rx, ry, gamma, k=1.0):
    m = Image.new('L', (W, H), 0)
    g = radial(2 * rx, 2 * ry, gamma)
    m.paste(g, (int(cx - rx), int(cy - ry)))
    return scale(m, k) if k != 1 else m

def grain(img, amt):
    n = Image.effect_noise(img.size, 64).filter(ImageFilter.GaussianBlur(0.5))
    n = n.point(lambda v: int(128 + (v - 128) * amt / 64))
    return ImageChops.add(img, Image.merge('RGB', (n, n, n)), 1, -128)

# ---------------------------------------------------------------- 1 ground
col = Image.new('RGB', (1, H))
sky = [(0, (9, 8, 30)), (700, (20, 14, 58)), (1500, (40, 20, 86)), (2150, (62, 26, 104)), (HOR, (78, 34, 112))]
sea = [(HOR, (6, 30, 38)), (2800, (4, 20, 26)), (H, (2, 9, 12))]
def sample(stops, y):
    for (y0, c0), (y1, c1) in zip(stops, stops[1:]):
        if y0 <= y <= y1: return lerp(c0, c1, (y - y0) / max(1, y1 - y0))
    return stops[-1][1]
for y in range(H):
    col.putpixel((0, y), sample(sky, y) if y < HOR else sample(sea, y))
img = col.resize((W, H))

# dusk haze around the opening (screen, never clips)
haze = radial_mask(PCX, PCY, 1500, 1300, 1.6)
haze.paste(0, (0, HOR, W, H))
img = ImageChops.screen(img, Image.composite(Image.new('RGB', (W, H), (70, 18, 84)), BLACK, haze))

# ---------------------------------------------------------------- 2 portal
# the void
void = Image.new('L', (W, H), 0)
ImageDraw.Draw(void).ellipse((PCX - PR, PCY - PR, PCX + PR, PCY + PR), fill=255)
void_s = void.filter(ImageFilter.GaussianBlur(2))
img = Image.composite(Image.new('RGB', (W, H), (3, 10, 16)), img, scale(void_s, 0.94))
# teal breath inside the void, rising from the lower rim
inner = radial_mask(PCX + 60, PCY + 180, PR * 0.95, PR * 0.85, 1.4, 0.55)
img = add_light(img, (0, 120, 120), ImageChops.multiply(inner, void_s))

# concentric hairlines inside (instrument of an unknown discipline)
rings = Image.new('L', (W, H), 0)
rd = ImageDraw.Draw(rings)
for i, r in enumerate([506, 468, 404, 312, 188]):
    rd.ellipse((PCX - r, PCY - r, PCX + r, PCY + r), outline=150 - i * 24, width=2)
img = add_light(img, TEAL, ImageChops.multiply(rings, void_s), 0.55)

# radial teal lines (open contour)
def ray_cap(a):
    # longest radius that keeps the line inside the margin box
    best = 2000
    ca, sa = math.cos(a), math.sin(a)
    if ca > 1e-6: best = min(best, (W - M - 30 - PCX) / ca)
    if ca < -1e-6: best = min(best, (M + 30 - PCX) / ca)
    if sa < -1e-6: best = min(best, (M + 200 - PCY) / sa)
    if sa > 1e-6: best = min(best, (HOR - 20 - PCY) / sa)
    return best
rays_t = Image.new('L', (W, H), 0)
rays_m = Image.new('L', (W, H), 0)
dt, dm = ImageDraw.Draw(rays_t), ImageDraw.Draw(rays_m)
N = 216
for i in range(N):
    a = -math.pi / 2 + i * 2 * math.pi / N
    up = max(0.0, -math.sin(a))
    rnd = random.random()
    r0 = PR + 34 + (rnd * 22 if i % 3 else 0)
    L = 70 + 260 * up ** 1.5 + 140 * rnd ** 3
    if i % 18 == 0: L += 260
    r1 = min(r0 + L, ray_cap(a))
    if r1 <= r0 + 10: continue
    steps = 14
    for s in range(steps):
        t0, t1 = s / steps, (s + 1) / steps
        ra, rb = r0 + (r1 - r0) * t0, r0 + (r1 - r0) * t1
        v = int(255 * (1 - t0) ** 1.7)
        d = dm if i % 18 == 0 else dt
        d.line((PCX + ra * math.cos(a), PCY + ra * math.sin(a), PCX + rb * math.cos(a), PCY + rb * math.sin(a)),
               fill=v, width=3 if i % 18 == 0 else 2)
img = add_light(img, TEAL, blur(rays_t, 14), 0.55)
img = add_light(img, TEAL, rays_t, 0.85)
img = add_light(img, MAG, blur(rays_m, 18), 0.7)
img = add_light(img, (255, 120, 230), rays_m, 0.9)

# broken outer arc - one-sided contour toward the open right
arc = Image.new('L', (W, H), 0)
R2 = 760
ImageDraw.Draw(arc).arc((PCX - R2, PCY - R2, PCX + R2, PCY + R2), start=-62, end=38, fill=170, width=2)
ImageDraw.Draw(arc).arc((PCX - R2 - 26, PCY - R2 - 26, PCX + R2 + 26, PCY + R2 + 26), start=-40, end=-12, fill=110, width=2)
img = add_light(img, TEAL, arc, 0.8)

# the rim: wide bloom, tight bloom, crisp band, white-hot core
rim = Image.new('L', (W, H), 0)
ImageDraw.Draw(rim).ellipse((PCX - PR, PCY - PR, PCX + PR, PCY + PR), outline=255, width=12)
# hotter toward the lower-left, where it 'opened'
hot = radial_mask(PCX - 260, PCY + 300, 900, 900, 0.9)
rim_w = ImageChops.multiply(rim, ImageChops.add(scale(hot, 0.75), Image.new('L', (W, H), 120)))
img = add_light(img, (160, 20, 150), blur(rim_w, 150), 1.7)
img = add_light(img, MAG, blur(rim_w, 70), 0.8)
img = add_light(img, MAG, blur(rim_w, 30), 1.4)
img = add_light(img, MAG, rim_w.filter(ImageFilter.GaussianBlur(3)), 1.0)
core = Image.new('L', (W, H), 0)
ImageDraw.Draw(core).ellipse((PCX - PR + 4, PCY - PR + 4, PCX + PR - 4, PCY + PR - 4), outline=255, width=3)
img = add_light(img, WHITE, ImageChops.multiply(core.filter(ImageFilter.GaussianBlur(1)), hot), 1.0)
# teal inner edge (the second hue piercing)
ie = Image.new('L', (W, H), 0)
ImageDraw.Draw(ie).ellipse((PCX - PR + 22, PCY - PR + 22, PCX + PR - 22, PCY + PR - 22), outline=255, width=4)
img = add_light(img, TEAL, blur(ie, 16), 0.5)
img = add_light(img, TEAL, ie.filter(ImageFilter.GaussianBlur(1.2)), 0.7)

# ---------------------------------------------------------------- 3 concrete mass
x0, y0, x1, y1 = SLAB
sw, sh = x1 - x0, y1 - y0
cloud = Image.effect_noise((sw // 24 + 1, sh // 24 + 1), 70).resize((sw, sh), Image.BICUBIC)
cloud2 = Image.effect_noise((sw // 6 + 1, sh // 6 + 1), 40).resize((sw, sh), Image.BICUBIC)
fine = Image.effect_noise((sw, sh), 30).filter(ImageFilter.GaussianBlur(0.7))
lum = ImageChops.add(ImageChops.add(cloud, cloud2, 2, 0), fine, 2, -40)
lum = lum.point(lambda v: int(max(0, min(255, 70 + (v - 128) * 0.55))))
# light from the opening: stronger toward the right edge and toward portal height
hx = Image.linear_gradient('L').rotate(90, expand=True).transpose(Image.FLIP_LEFT_RIGHT).resize((sw, sh))
hx = hx.point(lambda v: int(255 * (v / 255) ** 2.4))
vy = radial(sw * 2.6, sh * 1.6, 1.2)
vy_full = Image.new('L', (sw, sh), 0)
vy_full.paste(vy, (int(sw - vy.width / 2), int(PCY - y0 - vy.height / 2)))
light = ImageChops.multiply(hx, ImageChops.add(vy_full, Image.new('L', (sw, sh), 60)))
dark_c = Image.new('RGB', (sw, sh), (14, 16, 22))
mid_c = Image.new('RGB', (sw, sh), (112, 110, 124))
slab = Image.composite(mid_c, dark_c, lum)
slab = ImageChops.multiply(slab, Image.new('RGB', (sw, sh), (180, 180, 200)))
slab = ImageChops.add(slab, Image.composite(Image.new('RGB', (sw, sh), (120, 36, 120)), Image.new('RGB', (sw, sh), 0), scale(light, 1.25)))
# panels + tie holes (900x1800 mm proportion)
sd = ImageDraw.Draw(slab)
PW, PH = sw / 4, sw / 2
for k in range(1, 4):
    sd.line((k * PW, 0, k * PW, sh), fill=(8, 9, 13), width=2)
yy = 0.0
while yy < sh:
    sd.line((0, yy, sw, yy), fill=(8, 9, 13), width=2)
    yy += PH
for i in range(4):
    for j in range(int(sh / PH) + 1):
        for fx in (0.22, 0.78):
            for fy in (1 / 6, 1 / 2, 5 / 6):
                cx, cy = i * PW + fx * PW, j * PH + fy * PH
                if cy > sh - 10: continue
                lit = int(40 * (cx / sw) ** 2)
                sd.ellipse((cx - 7, cy - 7, cx + 7, cy + 7), fill=(6, 7, 10))
                sd.arc((cx - 8, cy - 8, cx + 8, cy + 8), start=20, end=110, fill=(70 + lit, 66 + lit // 2, 84 + lit))
# waterline darkening at the foot
foot = Image.linear_gradient('L').resize((sw, 260))
fm = Image.new('L', (sw, sh), 0); fm.paste(foot, (0, sh - 260))
slab = Image.composite(Image.new('RGB', (sw, sh), (4, 10, 14)), slab, scale(fm, 0.7))
slab = grain(slab, 22)
img.paste(slab, (x0, y0))

# the slit - same light as the opening, seen through the wall
SX = int(x0 + 3 * PW)
slit = Image.new('L', (W, H), 0)
ImageDraw.Draw(slit).rectangle((SX - 6, y0 + 300, SX + 6, y0 + 300 + 1720), fill=255)
fade = Image.linear_gradient('L').resize((W, 1720))
taper = Image.new('L', (W, H), 255)
taper.paste(fade.point(lambda v: int(255 * (1 - (v / 255)) ** 0.6 + 40) if v < 255 else 40), (0, y0 + 300))
sl = ImageChops.multiply(slit, taper)
clip = Image.new('L', (W, H), 0); ImageDraw.Draw(clip).rectangle(SLAB, fill=255)
img = add_light(img, MAG, ImageChops.multiply(blur(sl, 60), clip), 0.55)
img = add_light(img, MAG, blur(sl, 16), 0.8)
img = add_light(img, WHITE, sl.filter(ImageFilter.GaussianBlur(1.5)), 0.9)
# teal rim on the face that looks at the opening
er = Image.new('L', (W, H), 0)
ImageDraw.Draw(er).line((x1 - 2, y0 + 2, x1 - 2, y1), fill=255, width=3)
erm = ImageChops.multiply(er, radial_mask(x1, PCY, 400, 1300, 0.8))
img = add_light(img, TEAL, blur(erm, 10), 0.6)
img = add_light(img, TEAL, erm, 0.9)

# pier: a long low plane out to the figure
PIER = (x1, HOR - 26, 2120, HOR)
pd = ImageDraw.Draw(img)
pd.rectangle(PIER, fill=(10, 12, 18))
pt = Image.new('L', (W, H), 0)
ImageDraw.Draw(pt).line((x1, HOR - 26, 2120, HOR - 26), fill=255, width=2)
pt = ImageChops.multiply(pt, radial_mask(PCX - 100, HOR, 900, 300, 0.9))
img = add_light(img, MAG, pt, 1.0)

# ---------------------------------------------------------------- 4 silhouette
FX, FB, FHt = 1880, HOR - 26, 300
SS = 4
fs = Image.new('L', (60 * SS * 4, 110 * SS * 4), 0)
fdd = ImageDraw.Draw(fs)
k = FHt * SS / 100.0
ox, oy = fs.width / 2, fs.height - 4 * SS
def Q(x, y): return (ox + x * k, oy - y * k)
right = [(2.3, 86.6), (6.4, 84.9), (9.3, 83.2), (10.5, 80.6), (10.9, 76.5), (10.5, 68), (9.9, 58),
         (10.2, 46), (10.8, 33), (11.3, 22.5), (4.9, 21.6), (4.0, 11), (3.5, 0.4), (1.1, 0.4), (0.9, 11), (0.5, 21.2)]
left = [(-x, y) for x, y in reversed(right)]
fdd.polygon([Q(*pt) for pt in right + left], fill=255)
fdd.ellipse((*Q(-4.9, 99.6), *Q(4.9, 87.4)), fill=255)
fdd.polygon([Q(-2.3, 89), Q(2.3, 89), Q(2.5, 85.5), Q(-2.5, 85.5)], fill=255)
fs = fs.resize((fs.width // SS, fs.height // SS), Image.LANCZOS)
fig = Image.new('L', (W, H), 0)
fig.paste(fs, (int(FX - fs.width / 2), int(FB - fs.height + 4)))
img = Image.composite(Image.new('RGB', (W, H), (2, 4, 8)), img, fig)
rimf = ImageChops.subtract(fig, ImageChops.offset(fig, -2, 3))
img = add_light(img, (255, 110, 230), rimf, 0.9)

# ---------------------------------------------------------------- 5 reflection
RH = 1150
above = img.crop((0, HOR - RH, W, HOR)).transpose(Image.FLIP_TOP_BOTTOM)
refl = Image.new('RGB', (W, RH), 0)
y = 0
while y < RH:
    h = 3 + int(y / 120) + random.randint(0, 2)
    dx = int(random.gauss(0, 2 + y / 60))
    strip = above.crop((0, y, W, min(RH, y + h)))
    refl.paste(strip, (dx, y))
    y += h + (1 if y > 40 else 0)
refl = ImageChops.multiply(refl, Image.new('RGB', (W, RH), (110, 170, 175)))
dec = Image.linear_gradient('L').resize((W, RH)).point(lambda v: int(255 * 0.85 * (1 - v / 255) ** 1.6))
sea_box = img.crop((0, HOR, W, HOR + RH))
sea_box = Image.composite(ImageChops.lighter(sea_box, refl), sea_box, dec)
img.paste(sea_box, (0, HOR))

# ripple lines: the opening's light laid on still water, counted
rip = Image.new('L', (W, H), 0)
rpd = ImageDraw.Draw(rip)
yy, n = HOR + 14, 0
while yy < 3560:
    depth = (yy - HOR) / (3560 - HOR)
    half = (PR * 0.95) * (1 - 0.55 * depth) * (0.55 + 0.45 * random.random())
    off = random.gauss(0, 30)
    v = int(220 * (1 - depth) ** 1.4)
    rpd.line((PCX - half + off, yy, PCX + half + off, yy), fill=v, width=2)
    yy += 10 + int(depth * 26); n += 1
img = add_light(img, MAG, blur(rip, 12), 0.9)
img = add_light(img, TEAL, rip, 0.42)
# horizon hairline
hz = Image.new('L', (W, H), 0)
ImageDraw.Draw(hz).line((x1, HOR, W - M, HOR), fill=255, width=1)
img = add_light(img, (120, 80, 150), ImageChops.multiply(hz, radial_mask(PCX, HOR, 1400, 200, 0.7)), 0.9)

# ---------------------------------------------------------------- 6 grid
grid = Image.new('L', (W, H), 0)
gd = ImageDraw.Draw(grid)
for c in COLS:
    gd.line((c, M + 150, c, H - M - 180), fill=16, width=1)
gd.line((COLS[-1] + CW, M + 150, COLS[-1] + CW, H - M - 180), fill=16, width=1)
for i, c in enumerate(COLS):            # column ticks
    gd.line((c, M + 150, c, M + 172), fill=150, width=2)
gd.line((COLS[-1] + CW, M + 150, COLS[-1] + CW, M + 172), fill=150, width=2)
img = add_light(img, (150, 220, 220), grid, 0.55)

# ---------------------------------------------------------------- 7 giant hollow word
WORD = 'BIRINGAN'
F = font('Gloock-Regular.ttf', 420)
TR = 26
tmp = ImageDraw.Draw(Image.new('L', (1, 1)))
widths = [tmp.textlength(ch, font=F) for ch in WORD]
tw = sum(widths) + TR * (len(WORD) - 1)
lay = Image.new('L', (int(tw) + 200, 700), 0)
ld = ImageDraw.Draw(lay)
xx = 100
for ch, wd in zip(WORD, widths):
    ld.text((xx, 80), ch, font=F, fill=255); xx += wd + TR
bb = lay.getbbox(); lay = lay.crop(bb)
target_w = W - 2 * M
STRETCH = 2.05
lay = lay.resize((target_w, int(lay.height * target_w / lay.width * STRETCH)), Image.LANCZOS)
WY = 2860
big = Image.new('L', (W, H), 0); big.paste(lay, (M, WY))
edge = ImageChops.subtract(big.filter(ImageFilter.MaxFilter(5)), big.filter(ImageFilter.MinFilter(3)))
edge = edge.point(lambda v: 255 if v > 90 else 0).filter(ImageFilter.GaussianBlur(0.6))
# outline catches the light where it crosses the reflection / the slab
lit = ImageChops.add(Image.new('L', (W, H), 120), radial_mask(PCX, HOR + 300, 1300, 900, 1.0, 0.55))
img = add_light(img, (190, 240, 236), ImageChops.multiply(edge, lit), 0.85)
img = add_light(img, TEAL, blur(ImageChops.multiply(edge, radial_mask(PCX, HOR + 400, 900, 700, 1.2)), 12), 0.45)
WORD_BOTTOM = WY + lay.height

# ---------------------------------------------------------------- 8 whispers
d = ImageDraw.Draw(img)
def tracked(x, y, s, f, fill, track, anchor_right=False):
    w = sum(d.textlength(ch, font=f) for ch in s) + track * (len(s) - 1)
    if anchor_right: x -= w
    for ch in s:
        d.text((x, y), ch, font=f, fill=fill); x += d.textlength(ch, font=f) + track
    return w
JL = font('Jura-Medium.ttf', 34)
JS = font('Jura-Medium.ttf', 25)
MO = font('DMMono-Regular.ttf', 24)
PALE = (196, 236, 232)
DIM = (120, 150, 160)
tracked(M, M, 'MYSTICAL ESCAPE', JL, PALE, 14)
tracked(M, M + 56, 'NO. 01 / THE UNSEEN CITY', JS, DIM, 8)
tracked(W - M, M + 4, '12.07 N   124.98 E', MO, PALE, 4, anchor_right=True)
tracked(W - M, M + 52, 'ENGKANTO / THRESHOLD', MO, DIM, 4, anchor_right=True)
# caption, tucked under the slab's corner
cy = HOR + 50
d.line((M, cy - 16, M + 230, cy - 16), fill=(255, 120, 230), width=2)
tracked(M, cy + 4, 'FIG. 01', MO, PALE, 4)
tracked(M, cy + 40, 'CONCRETE / LIGHT / VOID', JS, DIM, 6)
# portal annotation (right, in the open contour)
ax = PCX + int(R2 * math.cos(math.radians(38))) + 30
ay = PCY + int(R2 * math.sin(math.radians(38))) + 12
tracked(W - M, ay, 'LAGUSAN', JS, (255, 150, 236), 10, anchor_right=True)
tracked(W - M, ay + 38, 'R 540', MO, DIM, 4, anchor_right=True)
# foot of the sheet
FY = H - M - 34
tracked(M, FY, 'ANG HINDI NAKIKITA', JL, PALE, 14)
tracked(W - M, FY + 6, 'SAMAR / PH / ' + str(n).zfill(3), MO, DIM, 4, anchor_right=True)

# ---------------------------------------------------------------- 9 finish
vig = radial_mask(W * 0.55, H * 0.45, W * 0.95, H * 0.78, 0.55)
img = Image.composite(img, ImageChops.multiply(img, Image.new('RGB', (W, H), (90, 90, 110))), vig)
img = grain(img, 13)

print('word box', M, WY, W - M, WORD_BOTTOM, '| foot text y', FY, '| ripples', n, '| label', ax, ay)
img.save(os.path.join(OUT, 'mystical-escape.png'), optimize=True)
img.resize((1500, 2100), Image.LANCZOS).save(os.path.join(OUT, 'mystical-escape-1500.png'))
img.resize((1000, 1400), Image.LANCZOS).save(os.path.join(OUT, 'preview.png'))
img.save(os.path.join(OUT, 'mystical-escape.pdf'), resolution=300)
