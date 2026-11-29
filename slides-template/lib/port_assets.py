"""
Artwork for the port-training decks (DAKO): navy stage backgrounds and a navy/gold Vietnam map.

    navy_bg()   deep navy gradient, optional faint port photo on one side, gold/blue light streaks, vignette
    navy_map()  Vietnam (with Hoàng Sa, Trường Sa) in DAKO blue with a gold rim glow
"""
import os

import numpy as np
from PIL import Image, ImageFilter


def _hex(c):
    c = c.lstrip('#')
    return np.array([int(c[i:i + 2], 16) for i in (0, 2, 4)], np.float32)


def navy_bg(out, w=1920, h=1080, base='04112A', mid='0B2A57', glow='1F6FD8', at=(0.78, 0.35), photo=None,
            photo_side='right', photo_alpha=0.16, streaks=True, seed=5):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    r = np.sqrt(((xx / w - at[0]) / 0.75) ** 2 + ((yy / h - at[1]) / 0.95) ** 2)
    t = np.clip(1 - r, 0, 1)[..., None] ** 1.5
    img = _hex(base) * (1 - t) + _hex(mid) * t
    img = img + (_hex(glow) - img) * (np.exp(-(r / 0.35) ** 2)[..., None] * 0.10)
    if photo:
        ph = Image.open(photo).convert('L')
        r0 = w / h
        iw, ih = ph.size
        if iw / ih > r0:
            nw = int(ih * r0)
            ph = ph.crop(((iw - nw) // 2, 0, (iw - nw) // 2 + nw, ih))
        else:
            nh = int(iw / r0)
            ph = ph.crop((0, (ih - nh) // 2, iw, (ih - nh) // 2 + nh))
        ph = np.asarray(ph.resize((w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(2)), np.float32) / 255
        ramp = np.clip((xx / w - 0.25) / 0.5, 0, 1) if photo_side == 'right' else np.clip((0.75 - xx / w) / 0.5, 0, 1)
        k = (ph * ramp * photo_alpha)[..., None]
        img = img + (_hex('9CC4FF') - img) * k
    if streaks:                                     # thin diagonal light streaks (gold + blue), like a quay at night
        rng = np.random.default_rng(seed)
        lay = np.zeros((h, w), np.float32)
        layg = np.zeros((h, w), np.float32)
        for i in range(7):
            x0 = rng.uniform(0.45, 1.1) * w
            wd = rng.uniform(1.5, 5)
            d = np.abs((xx - x0) + (yy - h) * 0.55) / wd
            band = np.exp(-d ** 2) * rng.uniform(0.25, 0.7)
            fade = np.clip(1 - yy / h * rng.uniform(0.6, 1.2), 0, 1)
            (layg if i % 3 == 0 else lay)[:] += band * fade
        img = img + (_hex('3E8BFF') - img) * (np.clip(lay, 0, 1) * 0.10)[..., None]
        img = img + (_hex('F2B21B') - img) * (np.clip(layg, 0, 1) * 0.08)[..., None]
    vg = np.sqrt(((xx / w - 0.5) / 0.72) ** 2 + ((yy / h - 0.5) / 0.72) ** 2)
    img *= np.clip(1.10 - vg * 0.42, 0.55, 1)[..., None]
    img += np.random.default_rng(seed).normal(0, 1.4, (h, w, 1))
    Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).save(out, quality=92)
    return out


def navy_map(out, w=1100):
    """Vietnam in DAKO blue with a gold rim; returns dict(path, frac=f(lon, lat) -> (fx, fy))."""
    import laodong_assets as LA
    tmp = out + '.base.png'
    LA.vn_regions(tmp, {k: 1 for k in LA.REGIONS}, highlight=[], w=w, base='1A4F93', low='F2B21B',
                  font_path=None, shadow=(0, 0, 0))             # island names are set as slide text (crisp)
    im = Image.open(tmp).convert('RGBA')
    a = im.split()[3]
    rim = a.filter(ImageFilter.MaxFilter(5))
    rim = Image.fromarray(np.clip(np.asarray(rim, np.int16) - np.asarray(a, np.int16), 0, 255).astype(np.uint8))
    glow = a.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(16)).point(lambda v: int(v * 0.5))
    canvas = Image.new('RGBA', im.size, (0, 0, 0, 0))
    g = Image.new('RGBA', im.size, (31, 111, 216, 0))
    g.putalpha(glow)
    canvas.alpha_composite(g)
    canvas.alpha_composite(im)
    edge = Image.new('RGBA', im.size, (242, 178, 27, 0))
    edge.putalpha(rim.filter(ImageFilter.GaussianBlur(0.7)))
    canvas.alpha_composite(edge)
    canvas.save(out, optimize=True)
    os.remove(tmp)
    lon0, lon1, lat0, lat1 = 101.9, 117.6, 7.6, 23.6
    return dict(path=out, frac=lambda lon, lat: ((lon - lon0) / (lon1 - lon0), (lat1 - lat) / (lat1 - lat0)))
