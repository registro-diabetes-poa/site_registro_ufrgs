"""Gera as ilustrações SVG do site (estilo plano, paleta do site).

Uso, na pasta do site:
    python ferramentas/gerar_ilustracoes.py assets/ilustracoes

Os sorteios usam sementes fixas: rodar de novo gera os mesmos arquivos.
Para mudar uma ilustração, edite o bloco dela abaixo e rode o script.
"""
import math, random, sys, pathlib

OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)

NAVY = '#1F3448'; BLUE = '#3B66AA'; BSOFT = '#6289C6'; BPALE = '#C9D7EE'
TEAL = '#2E9C86'; TSOFT = '#7CCBB8'; CORAL = '#D4553C'; CSOFT = '#E88B76'
YEL = '#F2BE42'; GRAY = '#B9C3CF'; GRAY2 = '#DDE2E8'; WHITE = '#FFFFFF'

def svg(name, w, h, body):
    (OUT / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}</svg>\n',
        encoding="utf-8", newline="\n")

def f(v): return f"{v:.1f}".rstrip("0").rstrip(".")

def person(x, y, h=40, c=NAVY, op=None):
    """Pictograma de pessoa; (x, y) = centro da base."""
    s = h / 40; r = 7 * s; w = 11 * s
    top = y - h + 2 * r + 2 * s
    o = f' fill-opacity="{op}"' if op else ''
    return (f'<g fill="{c}"{o}><circle cx="{f(x)}" cy="{f(y - h + r)}" r="{f(r)}"/>'
            f'<path d="M{f(x - w)} {f(y)}V{f(top + w)}a{f(w)} {f(w)} 0 0 1 {f(2 * w)} 0V{f(y)}z"/></g>')

def blob(cx, cy, rx, ry, seed, fill, op=None, n=9, amp=.13):
    rnd = random.Random(seed)
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n + rnd.uniform(-.15, .15)
        k = 1 + rnd.uniform(-amp, amp)
        pts.append((cx + rx * k * math.cos(a), cy + ry * k * math.sin(a)))
    d = f"M{f(pts[0][0])} {f(pts[0][1])}"
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f"C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(p2[0])} {f(p2[1])}"
    o = f' fill-opacity="{op}"' if op else ''
    return f'<path d="{d}z" fill="{fill}"{o}/>'

def rect(x, y, w, h, c, rx=0, extra=''):
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{f(rx)}" fill="{c}"{extra}/>'

def lines(x, y, widths, c=GRAY2, h=6, gap=11):
    return ''.join(rect(x, y + i * gap, w, h, c, h / 2) for i, w in enumerate(widths))

def cyl(x, y, w, h, c, ctop, ry=8):
    cx = x + w / 2
    return (rect(x, y, w, h, c) + f'<ellipse cx="{f(cx)}" cy="{f(y + h)}" rx="{f(w / 2)}" ry="{ry}" fill="{c}"/>'
            f'<path d="M{f(x)} {f(y + h / 2)}a{f(w / 2)} {ry} 0 0 0 {f(w)} 0" fill="none" stroke="{ctop}" stroke-width="3"/>'
            f'<ellipse cx="{f(cx)}" cy="{f(y)}" rx="{f(w / 2)}" ry="{ry}" fill="{ctop}"/>')

def arrow(x1, y, x2, c, sw=4):
    return (f'<path d="M{x1} {y}H{x2 - 8}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"/>'
            f'<path d="M{x2 - 12} {y - 8}L{x2} {y}L{x2 - 12} {y + 8}z" fill="{c}"/>')

LAND = ("M168 16C204 12 244 20 276 38C312 58 332 92 326 128C320 166 292 196 252 204"
        "C218 210 190 200 174 184C162 170 168 152 154 138C140 124 146 106 138 90"
        "C130 74 134 54 146 38C152 28 158 18 168 16Z")

def mapa(idp, pin=True, dots=()):
    g = (f'<defs><clipPath id="{idp}"><path d="{LAND}"/></clipPath></defs>'
         f'<path d="{LAND}" fill="#BFE0D4"/>'
         f'<g clip-path="url(#{idp})">'
         '<path d="M120 0H360V70L230 86L120 70Z" fill="#A9D6C6"/>'
         '<path d="M230 86L360 70V160L250 150Z" fill="#94CBB8"/>'
         '<path d="M120 140L250 150L360 160V220H120Z" fill="#B2DBCC"/>'
         '<path d="M120 70L230 86L360 70M230 86L250 150M130 140L250 150L360 160" fill="none" stroke="#fff" stroke-width="2.5"/>'
         '</g>')
    for (x, y, r) in dots:
        g += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{CORAL}" fill-opacity=".85"/>'
    if pin:
        g += (f'<path d="M262 118L251 100A13 13 0 1 1 273 100Z" fill="{CORAL}"/>'
              f'<circle cx="262" cy="92" r="5" fill="#fff"/>')
    return g

# ---------- marca (menu e rodapé)
svg("marca", 44, 30, person(8, 30, 22, BSOFT) + person(36, 30, 24, TEAL) + person(22, 30, 29, CORAL))

# ---------- multidão (Início)
rnd = random.Random(7)
cores = ['#C6D0DD', '#B5C2D2', '#A5B4C8', '#95A7BE', '#8699B3']
dest = {(0, 4), (1, 9), (2, 2), (2, 11), (3, 6), (4, 1), (4, 8), (1, 3), (3, 10)}
body = ''
for row in range(5):
    y = 46 + row * 40
    n = 13 if row % 2 == 0 else 12
    for i in range(n):
        x = (20 if row % 2 == 0 else 40) + 40 * i
        h = 34 + rnd.uniform(-4, 3)
        body += person(x, y, h, CORAL if (row, i) in dest else cores[row])
svg("multidao", 520, 210, body)

# ---------- objetivos (Início)
bars = [26, 40, 34, 54, 64, 82]
b = (rect(70, 40, 188, 128, BPALE, 6) + rect(64, 33, 188, 128, WHITE, 6)
     + rect(82, 48, 56, 7, NAVY, 3.5) + rect(82, 60, 36, 5, GRAY2, 2.5)
     + f'<path d="M82 144H234" stroke="{NAVY}" stroke-width="2"/>')
pts = []
for i, hgt in enumerate(bars):
    x = 92 + 24 * i
    b += rect(x, 144 - hgt, 14, hgt, BLUE if i == len(bars) - 1 else BSOFT)
    pts.append((x + 7, 144 - hgt - 14))
b += f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{CORAL}" stroke-width="3" stroke-linejoin="round"/>'
b += ''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="#fff" stroke="{CORAL}" stroke-width="2.5"/>' for x, y in pts)
b += (f'<circle cx="248" cy="148" r="20" fill="#fff" fill-opacity=".7" stroke="{NAVY}" stroke-width="6"/>'
      f'<path d="M262 162L282 182" stroke="{NAVY}" stroke-width="9" stroke-linecap="round"/>')
svg("obj-epidemiologia", 320, 200, b)

b = (rect(58, 30, 180, 118, NAVY, 8) + rect(67, 39, 162, 100, WHITE, 3)
     + rect(138, 148, 20, 14, NAVY) + rect(114, 160, 68, 8, NAVY, 4)
     + f'<circle cx="100" cy="74" r="18" fill="{BPALE}"/><circle cx="100" cy="68" r="6.5" fill="{BSOFT}"/>'
     + f'<path d="M89 87a11 11 0 0 1 22 0z" fill="{BSOFT}"/>'
     + rect(128, 60, 78, 7, NAVY, 3.5) + lines(128, 73, [60, 70])
     + f'<polyline points="80,126 104,116 128,120 152,104 176,110 204,96" fill="none" stroke="{TEAL}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>'
     + f'<circle cx="232" cy="40" r="21" fill="{TEAL}"/>'
     + '<path d="M222 40L229 47L243 33" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
     + f'<g transform="translate(258 150) rotate(-35)"><path d="M0 -11H-15a11 11 0 0 0 0 22H0z" fill="{CORAL}"/>'
       f'<path d="M0 -11H15a11 11 0 0 1 0 22H0z" fill="#fff"/></g>')
svg("obj-decisao", 320, 200, b)

b = ('<g transform="rotate(-9 150 110)">' + rect(97, 44, 112, 144, '#E9C2B5', 4) + rect(92, 38, 112, 144, WHITE, 4)
     + lines(106, 60, [70, 56, 64, 48]) + '</g>'
     + rect(129, 36, 112, 144, '#E9C2B5', 4) + rect(124, 30, 112, 144, WHITE, 4)
     + rect(138, 46, 60, 8, NAVY, 4) + lines(138, 62, [84, 76], h=5, gap=10)
     + rect(138, 86, 84, 48, '#E3EAF5', 3)
     + ''.join(rect(148 + 17 * i, 126 - hh, 10, hh, BLUE) for i, hh in enumerate([14, 24, 18, 32]))
     + lines(138, 144, [84, 60], h=5, gap=10)
     + f'<g transform="translate(256 116) rotate(32)">' + rect(-7, -46, 14, 72, YEL)
     + f'<path d="M-7 26H7L0 42z" fill="#F3D9B1"/><path d="M-2.4 36.6H2.4L0 42z" fill="{NAVY}"/>'
     + rect(-7, -58, 14, 10, CORAL, 2) + rect(-7, -49, 14, 4, GRAY) + '</g>')
svg("obj-ciencia", 320, 200, b)

# ---------- Sobre
b = (cyl(40, 30, 64, 34, BLUE, BSOFT) + cyl(40, 92, 64, 34, TEAL, TSOFT) + cyl(40, 154, 64, 34, CORAL, CSOFT)
     + f'<g fill="none" stroke="{NAVY}" stroke-width="3" stroke-linecap="round">'
       '<path d="M114 50C160 50 168 110 206 112"/><path d="M114 112H206"/><path d="M114 174C160 174 168 114 206 112"/></g>'
     + f'<path d="M202 104L216 112L202 120z" fill="{NAVY}"/>'
     + rect(224, 40, 104, 144, NAVY, 6))
for i in range(4):
    y = 64 + 30 * i
    b += f'<circle cx="244" cy="{y}" r="8" fill="{CORAL if i == 1 else BSOFT}"/>' + rect(258, y - 3, 52, 6, '#4A6280', 3)
svg("sobre-objetivo", 360, 220, b)

b = (blob(80, 110, 70, 96, 4, '#D5E3F3', n=7)
     + '<g fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round">'
       '<path d="M38 80q10-7 20 0t20 0"/><path d="M60 122q10-7 20 0t20 0"/><path d="M34 160q10-7 20 0t20 0"/></g>'
     + mapa("pa1", dots=()) + f'<g fill="{NAVY}"><circle cx="206" cy="56" r="4"/><circle cx="296" cy="150" r="4"/><circle cx="214" cy="176" r="4"/></g>')
svg("sobre-territorio", 360, 220, b)

b = (rect(66, 46, 150, 140, '#E6D3A6', 8) + rect(60, 40, 150, 140, WHITE, 8) + rect(60, 40, 150, 36, CORAL, 8)
     + rect(60, 60, 150, 16, CORAL) + rect(86, 28, 9, 22, NAVY, 4.5) + rect(175, 28, 9, 22, NAVY, 4.5))
for j in range(3):
    for i in range(4):
        c = CORAL if (i, j) == (0, 0) else (BPALE if j == 0 else GRAY2)
        b += rect(76 + 31 * i, 90 + 28 * j, 24, 19, c, 3)
b += person(242, 190, 66, NAVY) + person(304, 190, 70, TEAL) + person(274, 190, 58, BLUE) + person(330, 190, 48, CORAL)
svg("sobre-populacao", 360, 220, b)

nodes = [((74, 58), BLUE), ((288, 52), TEAL), ((312, 152), CORAL), ((60, 164), YEL), ((190, 196), BSOFT)]
b = '<g stroke="#9DB0C8" stroke-width="3">' + ''.join(f'<path d="M180 112L{x} {y}"/>' for (x, y), _ in nodes) + '</g>'
b += f'<circle cx="180" cy="112" r="40" fill="{NAVY}"/>' + person(180, 134, 46, WHITE)
for (x, y), c in nodes:
    r = 18 if y > 190 else 23
    b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
b += ''.join(rect(64 + 7 * i, 66 - hh, 5, hh, WHITE) for i, hh in enumerate([8, 14, 11]))
b += rect(286, 45, 4, 14, WHITE) + rect(281, 50, 14, 4, WHITE)
b += rect(306, 144, 12, 16, WHITE, 1.5) + rect(308.5, 148, 7, 2, CORAL) + rect(308.5, 152, 7, 2, CORAL)
b += f'<path d="M51 164L57 170L69 158" fill="none" stroke="{NAVY}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
b += f'<circle cx="190" cy="196" r="6" fill="none" stroke="#fff" stroke-width="3"/>'
svg("sobre-diferenciais", 360, 220, b)

# ---------- Dados (miniaturas)
b = f'<path d="M30 108H180" stroke="{NAVY}" stroke-width="2"/>'
for i, (a, c) in enumerate(zip([22, 36, 52, 66], [18, 30, 44, 56])):
    x = 40 + 36 * i
    b += rect(x, 108 - a, 12, a, BLUE) + rect(x + 13, 108 - c, 12, c, CORAL)
svg("dados-prevalencia", 210, 130, b)

b = ('<g transform="translate(-58 -4) scale(.62)">' + mapa("pa2", pin=False,
     dots=((200, 70, 9), (250, 110, 16), (290, 140, 7), (210, 160, 11), (280, 70, 6), (175, 120, 5))) + '</g>')
svg("dados-territorio", 210, 130, b)

b = (f'<path d="M30 100C48 62 66 60 80 80S108 104 128 72S160 34 180 36" fill="none" stroke="{NAVY}" stroke-width="3" stroke-dasharray="6 6"/>'
     f'<circle cx="30" cy="100" r="15" fill="{BLUE}"/><path d="M22 100L30 92L38 100V107H22z" fill="#fff"/>'
     f'<circle cx="80" cy="80" r="15" fill="{TEAL}"/>' + rect(77, 72, 6, 16, WHITE) + rect(72, 77, 16, 6, WHITE)
     + f'<circle cx="128" cy="72" r="15" fill="{CORAL}"/>' + rect(120, 64, 16, 16, WHITE, 2)
     + rect(126.5, 67, 3, 10, CORAL) + rect(123, 70.5, 10, 3, CORAL)
     + f'<circle cx="180" cy="36" r="15" fill="{NAVY}"/>'
     + f'<g transform="translate(180 36) rotate(-40)"><path d="M0 -5H-6a5 5 0 0 0 0 10H0z" fill="{YEL}"/>'
       '<path d="M0 -5H6a5 5 0 0 1 0 10H0z" fill="#fff"/></g>')
svg("dados-trajetoria", 210, 130, b)

# ---------- faixas de título das páginas internas
def plate(seed, dark=True):
    return blob(180, 104, 160, 92, seed, '#FFFFFF' if dark else NAVY, '.13' if dark else '.06')

b = plate(11) + rect(46, 36, 268, 148, WHITE, 8)
C = 2 * math.pi * 34
off = 0
for frac, c in ((.45, TEAL), (.3, CORAL), (.25, YEL)):
    b += (f'<circle cx="112" cy="112" r="34" fill="none" stroke="{c}" stroke-width="16" '
          f'stroke-dasharray="{f(C * frac)} {f(C)}" stroke-dashoffset="{f(-off)}" transform="rotate(-90 112 112)"/>')
    off += C * frac
b += rect(170, 56, 72, 7, NAVY, 3.5) + rect(170, 68, 46, 5, GRAY2, 2.5) + f'<path d="M170 160H296" stroke="{NAVY}" stroke-width="2"/>'
b += ''.join(rect(176 + 24 * i, 160 - hh, 15, hh, BLUE if i == 4 else BSOFT) for i, hh in enumerate([30, 52, 40, 70, 58]))
svg("banner-dados", 360, 210, b)

b = (plate(12) + cyl(26, 74, 70, 60, BLUE, BSOFT, ry=10) + arrow(104, 104, 134, WHITE)
     + rect(140, 60, 80, 88, WHITE, 6) + lines(152, 76, [56, 40, 50, 34], h=7, gap=15)
     + f'<circle cx="208" cy="79.5" r="4" fill="{TEAL}"/><circle cx="208" cy="94.5" r="4" fill="{TEAL}"/><circle cx="208" cy="109.5" r="4" fill="{YEL}"/>'
     + arrow(228, 104, 256, WHITE) + rect(262, 56, 74, 96, WHITE, 6)
     + f'<path d="M272 136H326" stroke="{NAVY}" stroke-width="2"/>'
     + ''.join(rect(276 + 13 * i, 136 - hh, 9, hh, CORAL if i == 3 else BSOFT) for i, hh in enumerate([22, 36, 28, 50])))
svg("banner-metodologia", 360, 210, b)

b = (plate(13)
     + '<g transform="rotate(-12 180 190)">' + rect(104, 48, 100, 128, WHITE, 4) + lines(118, 64, [66, 54, 70]) + rect(118, 104, 72, 40, '#FCF0D2', 3) + '</g>'
     + '<g transform="rotate(12 180 190)">' + rect(156, 48, 100, 128, WHITE, 4) + lines(170, 64, [66, 54, 70, 60, 48, 64, 52], gap=12) + '</g>'
     + rect(134, 38, 100, 132, NAVY, 4) + rect(130, 34, 100, 132, WHITE, 4) + rect(144, 48, 58, 9, CORAL, 4.5)
     + lines(144, 64, [72, 62], h=5, gap=10) + rect(144, 88, 72, 44, '#E3EAF5', 3)
     + ''.join(rect(152 + 16 * i, 124 - hh, 10, hh, BLUE) for i, hh in enumerate([12, 22, 16, 30]))
     + lines(144, 142, [72, 52], h=5, gap=10))
svg("banner-publicacoes", 360, 210, b)

b = (plate(14, dark=False)
     + '<g transform="rotate(-7 120 110)">' + rect(68, 40, 112, 140, WHITE, 6) + lines(84, 60, [70, 56, 76, 48, 66], gap=13)
     + f'<circle cx="152" cy="152" r="13" fill="{TEAL}"/>'
     + '<path d="M146 152L150.5 156.5L158.5 148" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></g>'
     + f'<path d="M206 30L262 50V104C262 142 238 166 206 180C174 166 150 142 150 104V50Z" fill="{NAVY}"/>'
     + f'<path d="M206 46L248 61V104C248 134 230 153 206 165C182 153 164 134 164 104V61Z" fill="{BLUE}"/>'
     + '<circle cx="206" cy="96" r="12" fill="#fff"/><path d="M200 102H212L216 130H196Z" fill="#fff"/>'
     + f'<path d="M282 138V120a15 15 0 0 1 30 0V138" fill="none" stroke="{GRAY}" stroke-width="8"/>'
     + rect(272, 130, 50, 42, YEL, 6) + f'<circle cx="297" cy="148" r="5" fill="{NAVY}"/>' + rect(295, 150, 4, 10, NAVY, 2))
svg("banner-transparencia", 360, 210, b)

b = (plate(15, dark=False)
     + rect(66, 72, 150, 104, '#D9A82E', 6) + rect(60, 66, 150, 104, WHITE, 6)
     + f'<path d="M64 70L135 124L206 70" fill="none" stroke="{NAVY}" stroke-width="4" stroke-linejoin="round"/>'
     + f'<path d="M64 166L116 120M206 166L154 120" stroke="{GRAY2}" stroke-width="3"/>'
     + rect(196, 30, 110, 66, NAVY, 14) + f'<path d="M222 94L214 118L244 94z" fill="{NAVY}"/>'
     + ''.join(f'<circle cx="{x}" cy="63" r="6" fill="#fff"/>' for x in (229, 251, 273))
     + rect(250, 112, 70, 44, CORAL, 12) + f'<path d="M300 154L310 172L286 154z" fill="{CORAL}"/>'
     + lines(264, 126, [42, 28], c=WHITE, h=5, gap=10))
svg("banner-contato", 360, 210, b)

# Equipe: fileira larga de pessoas (lembra o ELSA)
rnd = random.Random(3)
cols = [WHITE, BPALE, YEL, WHITE, CSOFT, BPALE, TSOFT, WHITE, YEL, BPALE]
b = rect(0, 138, 1200, 2, WHITE, 0, ' fill-opacity=".45"')
x = 30
i = 0
while x < 1180:
    child = rnd.random() < .18
    h = rnd.uniform(44, 54) if child else rnd.uniform(78, 112)
    b += person(x, 138, h, cols[i % len(cols)])
    x += rnd.uniform(40, 62) if not child else rnd.uniform(30, 40)
    i += 1
svg("banner-equipe", 1200, 140, b)
print("ok", len(list(OUT.glob("*.svg"))))
