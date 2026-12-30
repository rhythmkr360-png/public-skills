#!/usr/bin/env python3
"""Make abstract phone wallpapers (colour and shape only, no objects or text).

Usage:
  python3 wallpapers.py STYLE OUT.png [--size 1080x2340] [--colors "#hex,#hex,..."] [--seed N]
STYLE: rings | bars | swirl | aurora | mist   (see SKILL.md)
Colours go dark -> light unless noted. Needs numpy and Pillow.
"""
import argparse, numpy as np
from PIL import Image, ImageFilter

DEFAULTS = {
    'rings':  ['#0A2878', '#1E64D2', '#78B4F5', '#D2E6FF'],
    'bars':   ['#18100A', '#8C5A28', '#E1B464', '#FAE4AA'],   # first = background
    'swirl':  ['#FAE2E8', '#F0BED2', '#C8AAEB', '#9678C8'],
    'aurora': ['#0A1E1C', '#10322A', '#5AE696'],             # bg top, bg mid, light colour
    'mist':   ['#F6F2EA', '#E8E0D4', '#786858'],             # sky top, sky bottom, nearest layer
}

def hexes(s): return [tuple(int(h.lstrip('#')[i:i+2], 16) for i in (0, 2, 4)) for h in s]

def ramp(stops, t):
    t = np.clip(t, 0, 1); n = len(stops) - 1; out = np.zeros(t.shape + (3,), np.float32)
    for i in range(n):
        a, b = np.array(stops[i], np.float32), np.array(stops[i+1], np.float32)
        m = (t >= i/n) & (t <= (i+1)/n); tt = (t*n - i)[m][:, None]; out[m] = a*(1-tt) + b*tt
    return out

def blur(a, r): return np.asarray(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32)

def make(style, w, h, cols, seed):
    Y, X = np.mgrid[0:h, 0:w].astype(np.float32); U, V = X/w, Y/h; rng = np.random.default_rng(seed)
    if style == 'rings':      # glossy concentric arcs from an off-canvas centre
        d = np.sqrt((U*w + 0.35*w)**2 + (V*h - 0.15*h)**2)/w
        base = ramp(cols, V*0.8 + U*0.3); ph = (d*4.2) % 1.0
        hl = np.exp(-((ph-0.97)/0.02)**2) + np.exp(-(ph/0.02)**2)
        a = blur(base*(0.82 + 0.18*ph)[..., None] + hl[..., None]*90, 1.2*w/660)
    elif style == 'bars':     # stepped columns, each a vertical gradient
        a = np.zeros((h, w, 3), np.float32) + np.array(cols[0], np.float32)
        tops = sorted(rng.uniform(0.2, 0.65, 4), reverse=True)
        for i, t0 in enumerate(tops):
            x0, x1 = int(i*w/4), int((i+1)*w/4); m = V[:, x0:x1] >= t0
            a[:, x0:x1][m] = ramp(cols, (V[:, x0:x1]-t0)/(1-t0))[m]
            a[:, x0:x0+max(2, w//330)][V[:, x0:x0+max(2, w//330)] >= t0] *= 0.6
    elif style == 'swirl':    # twisted angle field, heavily blurred
        dx, dy = U-0.55, (V-0.55)*h/w; r = np.sqrt(dx*dx + dy*dy); th = np.arctan2(dy, dx) + r*5.5
        a = blur(ramp(cols, (0.5 + 0.5*np.sin(th)*np.exp(-r*1.2))*0.9 + V*0.25), 25*w/660)
    elif style == 'aurora':   # vertical light streaks rising from a curved band
        a = ramp([cols[0], cols[1], cols[0]], V); cv = 0.55 + 0.12*np.sin(U*3.2 + 0.5); m = np.zeros((h, w), np.float32)
        for _ in range(140):
            x = rng.uniform(0, 1); wd = rng.uniform(0.002, 0.02); ht = rng.uniform(0.08, 0.35); c = 0.55 + 0.12*np.sin(x*3.2 + 0.5)
            m += np.exp(-((U-x)/wd)**2) * (np.clip(1-(c-V)/ht, 0, 1)*(V < c))**2 * rng.uniform(0.3, 1)
        m += np.exp(-((V-cv)/0.02)**2)*0.8
        m = blur(np.repeat(m[..., None]*90, 3, 2), 3*w/660)[..., 0]/90
        a = a + m[..., None]*np.array(cols[2], np.float32)*0.55
    elif style == 'mist':     # soft wavy layers getting darker and sharper toward the bottom
        a = ramp([cols[0], cols[1]], V)
        for i in range(6):
            amp = 0.025 + i*0.006; yl = 0.42 + i*0.09 + amp*np.sin(U*rng.uniform(4, 9) + rng.uniform(0, 6)) + amp*0.5*np.sin(U*rng.uniform(13, 21))
            m = np.clip((V-yl)*h/(18*h/1430), 0, 1)
            col = ramp([cols[1], cols[2]], np.array([i/5]))[0]
            a = blur(a*(1-m[..., None]) + col*m[..., None], (6-i)*w/660)
    else: raise SystemExit('unknown style ' + style)
    a += rng.normal(0, 4, (h, w, 1))                                   # fine grain: always last
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('style'); p.add_argument('out')
    p.add_argument('--size', default='1080x2340'); p.add_argument('--colors'); p.add_argument('--seed', type=int, default=1)
    o = p.parse_args(); w, h = map(int, o.size.lower().split('x'))
    cols = hexes(o.colors.split(',')) if o.colors else hexes(DEFAULTS[o.style])
    make(o.style, w, h, cols, o.seed).save(o.out); print('saved', o.out)
