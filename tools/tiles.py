"""Vloer- en deurmattegel voor Luierloop: de opbouw van de oude 8-bit tegels, uitgewerkt als fijne pixel-art.

Draai:  python3 tools/tiles.py   (schrijft assets/floor.png en assets/mat.png)
- Alle ruis is periodiek, dus de tegels zijn naadloos.
- Ze worden direct op eindresolutie gemaakt en tot een paar tinten teruggebracht, zodat ze scherp blijven
  (in het spel is 1 tegelpixel 0,5 schermpixel; de vloer beslaat 2x2 vakjes).
"""
import os
import numpy as np
from PIL import Image

ASSETS = os.path.join(os.path.dirname(__file__), '..', 'assets')

def periodic_noise(n, seed, sx, sy):
    """Naadloze ruis, periodiek vervaagd via de FFT. Grote sx = glad in de x-richting (strepen in de lengte)."""
    rng = np.random.default_rng(seed)
    f = np.fft.fft2(rng.standard_normal((n, n)))
    ky = np.fft.fftfreq(n)[:, None]; kx = np.fft.fftfreq(n)[None, :]
    f *= np.exp(-((kx * sx) ** 2 + (ky * sy) ** 2) * 20)
    out = np.real(np.fft.ifft2(f))
    return (out - out.mean()) / (out.std() + 1e-9)

def hexrgb(h): return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)

def posterize(a, colors):
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGB')
    img = img.quantize(colors=colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert('RGB')
    return np.asarray(img).astype(float)

def save(a, name, colors=None):
    if colors: a = posterize(a, colors)
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGB').save(os.path.join(ASSETS, name + '.png'))

def floor():
    N = 192                                               # 2x2 vakjes van 48 schermpixels
    base, seam = hexrgb('#b07c55'), hexrgb('#4f311d')
    grain = periodic_noise(N, 1, 40, 1.5)
    fine = periodic_noise(N, 2, 1.0, 1.0)
    a = np.zeros((N, N, 3)) + base
    yy, xx = np.mgrid[:N, :N]
    rowh = N // 4                                         # 4 rijen planken, 2 per vakje, zoals de oude vloer
    joints = [(0.30, 0.80), (0.05, 0.55), (0.42, 0.92), (0.18, 0.68)]   # verspringende kopse naden
    tints = [1.0, 0.94, 1.03, 0.97]
    for row in range(4):
        y0 = row * rowh
        band = (yy >= y0) & (yy < y0 + rowh)
        js = [int(j * N) for j in joints[row]]
        for k, (j0, j1) in enumerate(zip(js, js[1:] + [js[0] + N])):     # per plank een eigen tint
            m = band & (((xx - j0) % N) < (j1 - j0))
            a[m] *= tints[(row + k) % 4]
        a[band] += (grain[band] * 6)[:, None] + (fine[band] * 2)[:, None]
        ry = (yy - y0).astype(float)
        a[band & (ry >= 2) & (ry < 4)] += 16                # lichtrandje onder de naad
        a[band & (ry > rowh - 4)] -= 14                     # schaduw onderaan de plank
        a[band & (ry < 2)] = seam
        for j in js:
            d = (xx - j) % N
            a[band & (d < 2)] = seam
            a[band & (d >= 2) & (d < 4)] += 12
        for k, j in enumerate(js):                          # een lichtere nerfveeg per plank, telkens ergens anders
            cx, cy = (j + 18 + 11 * row + 7 * k) % N, y0 + 12 + (row * 5 + k * 9) % 20
            m = band & (np.abs(yy - cy) < 1) & (((xx - cx) % N) < 16)
            a[m] += 10
    save(a, 'floor', 10)

def mat():
    N = 96                                                # 1 vakje
    edge, fill, dot, rim = hexrgb('#2f6f52'), hexrgb('#459a5f'), hexrgb('#9ad06a'), hexrgb('#2f7a4a')
    fib = periodic_noise(N, 3, 0.6, 0.6); weave = periodic_noise(N, 4, 3, 0.4)
    yy, xx = np.mgrid[:N, :N]
    a = np.zeros((N, N, 3)) + fill
    a += (fib * 4)[..., None] + (weave * 8)[..., None]
    hatch = ((xx + yy) % 6 < 2) & (((xx // 6) + (yy // 6)) % 2 == 0)   # korte schuine streepjes: kokosvezel
    a[hatch] *= 0.9
    hatch2 = ((xx - yy) % 6 < 2) & (((xx // 6) + (yy // 6)) % 2 == 1)
    a[hatch2] *= 1.06
    d = np.minimum(np.minimum(xx, N - 1 - xx), np.minimum(yy, N - 1 - yy))   # rand van de tegel
    a[d < 4] = a[d < 4] * 0.5 + edge * 0.5
    a[d < 2] = edge
    a = posterize(a, 7)                                   # eerst de achtergrond in een paar tinten, dan de stippen
    for i in range(4):                                    # stippellijn in het midden, zoals de oude mat
        cx, cy = N * (2 + i * 4 + 1) / 16, N / 2
        r = np.hypot(xx + 0.5 - cx, yy + 0.5 - cy) / (N / 16 * 0.8)
        a[r < 1.25] = rim
        a[r < 1] = dot
        a[(r < 0.55) & (yy + 0.5 < cy)] += 16
    save(a, 'mat')

if __name__ == '__main__':
    floor(); mat(); print('klaar')
