"""Generate an organic leaf-and-window light shadow (gobo) as SVG.

  python3 gobo.py out.svg [seed]

Use it as <img class="gobo"> with mix-blend-mode:multiply, opacity ~.2, BEHIND devices,
plus a second copy at ~.05 above them. Never let it sit strongly on screens: UI must stay crisp.
Two depth layers (sharp near leaves, blurred far leaves) and a diagonal fade avoid the
'stamped repeating chevrons' look that reads as procedural.
"""
import random, math, sys, os
out = sys.argv[1] if len(sys.argv) > 1 else 'gobo.svg'
random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 21)
W, H = 1600, 1000

def leaf(x, y, ang, L):
    w = L * random.uniform(.34, .48)
    c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    P = lambda u, v: (x + u * c - v * s, y + u * s + v * c)
    a, b, c1, c2 = P(-L/2, 0), P(L/2, 0), P(-L*.1, w*.62), P(-L*.1, -w*.62)
    return f'<path d="M{a[0]:.1f},{a[1]:.1f} Q{c1[0]:.1f},{c1[1]:.1f} {b[0]:.1f},{b[1]:.1f} Q{c2[0]:.1f},{c2[1]:.1f} {a[0]:.1f},{a[1]:.1f}Z"/>'

def branch(x, y, a, n, store, scale):
    pts = []
    for i in range(n):
        a += random.uniform(-9, 9); step = random.uniform(16, 26) * scale
        x += math.cos(math.radians(a)) * step; y += math.sin(math.radians(a)) * step
        pts.append((x, y))
        if random.random() < .55:
            for sgn in (-1, 1):
                if random.random() < .8:
                    la = a + sgn * random.uniform(28, 75); L = random.uniform(30, 80) * scale * (1 - i / n * .5)
                    store.append(leaf(x + math.cos(math.radians(la)) * L * .52, y + math.sin(math.radians(la)) * L * .52, la, L))
    store.append('<path d="M' + ' L'.join(f'{px:.1f},{py:.1f}' for px, py in pts) + f'" fill="none" stroke="#000" stroke-width="{3*scale:.1f}"/>')

near, far = [], []
for _ in range(3): branch(random.uniform(1100, 1700), random.uniform(-120, 80), random.uniform(120, 160), random.randint(24, 34), near, 1.0)
for _ in range(4): branch(random.uniform(500, 1700), random.uniform(-200, 200), random.uniform(100, 170), random.randint(20, 30), far, 1.6)
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs><filter id="n" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="5"/></filter>
<filter id="f" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="16"/></filter>
<filter id="w"><feGaussianBlur stdDeviation="40"/></filter>
<linearGradient id="fade" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset=".55" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="m"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask></defs>
<g mask="url(#m)"><g filter="url(#w)" fill="#000" opacity=".35"><rect x="300" y="-400" width="180" height="2000" transform="rotate(28 0 0)"/></g>
<g filter="url(#f)" fill="#000" opacity=".55">{''.join(far)}</g>
<g filter="url(#n)" fill="#000" opacity=".9">{''.join(near)}</g></g></svg>'''
open(out, 'w').write(svg)
open(os.path.join(os.path.dirname(os.path.abspath(out)), 'grain.svg'), 'w').write(
    '<svg xmlns="http://www.w3.org/2000/svg" width="300" height="300"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="3" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter><rect width="300" height="300" filter="url(#n)"/></svg>')
print('wrote', out)
