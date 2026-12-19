"""Rook Dispatch 4.3 trailer v2: artifact beats, arsenal montage, superhero score."""
import math, os, sys, random, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from multiprocessing import Pool

W, H, FPS = 1920, 1080, 24
CH = int(W / 2.39); BAR = (H - CH) // 2
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'frames2'); SHOTS = os.path.join(HERE, 'shots')
AV = '/System/Library/Fonts/Avenir Next.ttc'
FONTS = {'heavy': (AV, 8), 'bold': (AV, 0), 'demi': (AV, 2), 'medium': (AV, 5), 'regular': (AV, 7), 'italic': (AV, 4),
         'light': (AV, 10), 'mono': ('/System/Library/Fonts/SFNSMono.ttf', 0), 'sf': ('/System/Library/Fonts/SFNS.ttf', 0)}
INK, MUTE, HOT, EMBER, STEEL = (243, 244, 247), (150, 158, 178), (255, 64, 96), (255, 120, 50), (200, 210, 228)

def T(text, size, font='heavy', y=0, x=0, color=INK, metal=False, track=0, t0=0.0, t1=None, anim='fade', glow=False, sweep=False, align='center'):
    return dict(k='t', text=text, size=size, font=font, y=y, x=x, color=color, metal=metal, track=track, t0=t0, t1=t1, anim=anim, glow=glow, sweep=sweep, align=align)
def R(w, h, y, x=0, color=EMBER, t0=0.0, t1=None, alpha=255, anim='fade'):
    return dict(k='r', w=w, h=h, y=y, x=x, color=color, t0=t0, t1=t1, anim=anim, align='center', sweep=False, glow=False, alpha=alpha)
def I(name, w, x=0, y=0, t0=0.0, t1=None, anim='slide'):
    return dict(k='i', name=name, w=w, x=x, y=y, t0=t0, t1=t1, anim=anim, align='center', sweep=False, glow=False)
KICK = lambda s, y=-300, t0=.1: T(s, 24, 'medium', y=y, color=MUTE, track=16, t0=t0)

def shots(kicker, items, dur):
    """Artifact beat: screenshots cut in one after another, each with a label."""
    step = dur / len(items); el = [KICK(kicker, y=-362)]
    for k, (name, label) in enumerate(items):
        t0, t1 = k * step, (k + 1) * step if k < len(items) - 1 else None
        el += [I(name, 760, y=-28, t0=t0, t1=t1), T(label, 30, 'demi', y=280, t0=t0 + .05, t1=t1, anim='cut')]
    return el

ARSENAL = [('context', 'Working context'), ('interviews', 'Interview synthesis'), ('tickets', 'Ticket synthesis'), ('bothpiles', 'Both piles'),
           ('pings', 'Ping synthesis'), ('stress', 'Stress test'), ('dispatch', 'Dispatch after 4.2'), ('onepager', 'Missed-pings one-pager'),
           ('codetour', 'Code tour'), ('stackrank', 'Stack rank'), ('revert', 'Revert model'), ('scorerule', 'Score-rule model'),
           ('brief', 'The brief'), ('prototype', 'Prototype'), ('pitch', 'Pitch')]
def arsenal():
    el = [KICK('EVERYTHING WE BUILT', y=-350, t0=0)]
    cw, chh = 280, 175; cols = 5
    for k, (n, lab) in enumerate(ARSENAL):
        r, c = divmod(k, cols); x = (c - 2) * (cw + 34); y = -212 + r * (chh + 30)
        el += [I(n, cw, x=x, y=y, t0=.25 + .2 * k, anim='cut'), T(lab, 17, 'medium', x=x, y=y + chh / 2 + 18, color=STEEL, t0=.3 + .2 * k)]
    el += [R(W, CH, 0, color=(0, 0, 0), alpha=205, t0=4.3), T('FIVE MODULES. ONE PLAN.', 120, metal=True, sweep=True, glow=True, anim='cut', t0=4.3)]
    return el

SCENES = [
 dict(d=4, mus='intro', el=[T('ROOK INDUSTRIES', 28, 'medium', y=-14, color=MUTE, track=18, t0=.5), T('PRESENTS', 22, 'medium', y=36, color=MUTE, track=14, t0=1.2)]),
 dict(d=4, mus='intro', hits=[(0, 'big')], el=[T('12 AUGUST', 26, 'medium', y=-120, color=MUTE, track=16, t0=.3), T('RELEASE 4.2 SHIPS', 150, metal=True, sweep=True, glow=True, anim='cut', y=6)]),
 dict(d=4, mus='intro', el=[T('It was meant to make Dispatch faster.', 58, 'regular', t0=.2)]),
 dict(d=6, mus='tension', hits=[(0, 'mid'), (2, 'mid'), (4, 'big')], el=[
   T('PINGS VANISHED.', 112, anim='cut', t1=2), T('PHONES WENT QUIET.', 112, anim='cut', t0=2, t1=4), T('COMPLAINTS TRIPLED.', 112, anim='cut', color=HOT, glow=True, t0=4)]),
 dict(d=4, mus='tension', hits=[(1.5, 'mid')], el=[T('CALLOUTS NOBODY ANSWERED', 26, 'medium', y=-160, color=MUTE, track=14, t0=.2),
   T('5.5%', 170, x=-360, y=10, anim='cut', t0=.5), T('→', 100, 'sf', color=MUTE, t0=1.0), T('11.1%', 170, x=370, y=10, anim='cut', color=HOT, glow=True, t0=1.5)]),
 dict(d=4, mus='build', el=[T('TWO WEEKS LATER', 26, 'medium', y=-130, color=MUTE, track=16, t0=.2), T('A new PM arrives.', 74, 'demi', y=-20, t0=.5),
   T('No handoff.   No overlap.   No map.', 44, 'regular', y=72, color=MUTE, t0=1.6)]),
 dict(d=4, mus='build', riser=True, el=[T('The answer was already out there.', 56, 'regular', y=-34, t0=.2), T('Scattered.', 56, 'italic', y=50, color=EMBER, t0=1.4)]),
 dict(d=3, mus='action', hits=[(0, 'big')], el=[T('LISTEN', 210, metal=True, sweep=True, glow=True, anim='cut', y=-24), T('4 HANDLER INTERVIEWS   ·   155 SUPPORT TICKETS', 26, 'medium', y=124, color=MUTE, track=10, t0=.5)]),
 dict(d=4, mus='action', whoosh=[0, 1.33, 2.67], el=shots('MODULE 2   ·   SUPER HEARING', [('interviews', 'Four handler interviews, synthesised'), ('tickets', 'Every support ticket since June'), ('bothpiles', 'Both piles, side by side')], 4)),
 dict(d=3, mus='action', hits=[(0, 'big')], el=[T('COUNT', 210, metal=True, sweep=True, glow=True, anim='cut', y=-24), T('1,696 PINGS   ·   1,319 CALLOUTS   ·   EVERY ONE REPLAYED', 26, 'medium', y=124, color=MUTE, track=10, t0=.5)]),
 dict(d=4, mus='action', whoosh=[0, 1, 2, 3], el=shots('MODULE 3   ·   REWIND', [('pings', 'The ping data'), ('stress', 'A stress test of every theory'), ('dispatch', 'Dispatch after 4.2'), ('onepager', 'The missed-pings one-pager')], 4)),
 dict(d=4, mus='action', hits=[(0, 'big')], el=[T('LOOK INSIDE', 170, metal=True, sweep=True, glow=True, anim='cut', y=-150),
   T('PING_WAIT = 60          # was 90', 38, 'mono', x=-470, y=30, color=STEEL, align='left', t0=.6),
   T('on miss:  score −0.12    # same as a "no"', 38, 'mono', x=-470, y=90, color=STEEL, align='left', t0=1.1),
   T('recovery: none', 38, 'mono', x=-470, y=150, color=EMBER, align='left', t0=1.6)]),
 dict(d=2, mus='action', whoosh=[0], el=shots('MODULE 4   ·   X-RAY VISION', [('codetour', 'A tour of the routing code')], 2)),
 dict(d=5, mus='action', ticks=[.5, 1, 1.5, 2, 2.5], el=[T('RANK EVERY CAUSE', 110, metal=True, sweep=True, anim='cut', y=-240)] + sum([[
   T(str(k + 1), 46, 'heavy', x=-560, y=-110 + 72 * k, color=EMBER, align='left', t0=.5 + .5 * k, anim='cut'),
   T(s, 46, 'demi', x=-490, y=-110 + 72 * k, color=INK if k == 0 else (178, 184, 200), align='left', t0=.5 + .5 * k, anim='cut')]
   for k, s in enumerate(['A 60-second window, too short for a yes', 'Pings that never arrive', 'One miss, and nobody comes',
                          'A miss that counts as "no", forever', 'A headline number that hid it all'])], [])),
 dict(d=2, mus='action', whoosh=[0], el=shots('THE STACK RANK', [('stackrank', 'Likelihood × impact, with everything ruled out')], 2)),
 dict(d=3, mus='action', hits=[(0, 'big')], el=[T('CHALLENGE', 190, metal=True, sweep=True, glow=True, anim='cut', y=-40),
   T('HELEN   ·   MARCUS   ·   WEN   ·   SOFIA   ·   RAVI   ·   NADIA', 26, 'medium', y=96, color=STEEL, track=10, t0=.5),
   T('SIX STAKEHOLDERS   ·   TWO MODELS   ·   THREE ROUNDS   ·   ALL SIGNED OFF', 22, 'medium', y=146, color=MUTE, track=8, t0=1.0)]),
 dict(d=3, mus='action', hits=[(0, 'big')], el=[T('TEST', 210, metal=True, sweep=True, glow=True, anim='cut', y=-30),
   T('EVERY CALLOUT SINCE JUNE, REPLAYED THROUGH THE CODE', 24, 'medium', y=118, color=MUTE, track=8, t0=.5)]),
 dict(d=4, mus='action', whoosh=[0, 2], el=shots('THE MODELS', [('revert', 'What going back to 90 seconds buys'), ('scorerule', 'Why four responders lost their own areas')], 4)),
 dict(d=5, mus='quiet', hits=[(2, 'mid')], el=[T('OLD TOWN', 26, 'medium', y=-210, color=MUTE, track=16, t0=.1), T('VESPER', 130, metal=True, y=-110, t0=.2),
   T('61/72', 150, x=-320, y=70, t0=1.0, anim='cut'), T('→', 90, 'sf', y=60, color=MUTE, t0=1.5), T('5/34', 150, x=320, y=70, color=HOT, glow=True, t0=2.0, anim='cut'),
   T('FIRST CALLS IN HIS OWN AREA, BEFORE AND AFTER', 22, 'medium', y=200, color=MUTE, track=8, t0=2.5)]),
 dict(d=6, mus='quiet', quiet=True, el=[T('“It didn’t used to feel like a fair race.”', 66, 'italic', y=-24, t0=.5), T('AUNT DOT   ·   HIS HANDLER', 24, 'medium', y=80, color=MUTE, track=14, t0=1.8)]),
 dict(d=4, mus='stop', riser_in=True, hits=[(0, 'huge')], el=[T("ONE NUMBER WON'T FIX IT", 124, metal=True, sweep=True, glow=True, anim='cut')]),
 dict(d=6, mus='hero', ticks=[.5, 1, 1.5, 2], el=[T('THE PLAN', 26, 'medium', y=-210, color=MUTE, track=16, t0=.1)] + sum([[
   R(330, 4, -100, x=x, t0=.5 + .5 * k), T(a, 40, 'demi', x=x, y=-40, t0=.5 + .5 * k), T(b, 26, 'regular', x=x, y=14, color=MUTE, t0=.65 + .5 * k)]
   for k, (x, a, b) in enumerate([(-690, '90 seconds', 'a two-week test of 75–90s'), (-230, 'Handlers alerted', 'before the job moves on'),
                                   (230, 'Delivery you can see', 'sent · arrived · on screen'), (690, 'A score that forgives', 'once the phones check out')])], [])),
 dict(d=4, mus='hero', whoosh=[0, 1.33, 2.67], el=shots('MODULE 5   ·   SUPER SPEED', [('brief', 'The brief for Helen'), ('prototype', "Vesper's phone and Dot's, click by click"), ('pitch', 'The one-minute pitch')], 4)),
 dict(d=6, mus='hero', whoosh=[.25 + .2 * k for k in range(0, 15, 3)], hits=[(4.3, 'big')], el=arsenal()),
 dict(d=4, mus='hero', hits=[(0, 'mid'), (2, 'big')], el=[T('A FAIR RACE.', 124, anim='cut', y=-66), T('SOMEONE WHO KNOWS.', 124, anim='cut', y=84, color=EMBER, glow=True, t0=2.0)]),
 dict(d=6, mus='title', riser_in=True, hits=[(0, 'huge')], el=[T('ROOK DISPATCH', 28, 'medium', y=-160, color=MUTE, track=18, t0=.5), T('RELEASE 4.3', 200, metal=True, sweep=True, glow=True, anim='cut', y=-20),
   T('EVERY PING COUNTS', 30, 'medium', y=130, color=STEEL, track=22, t0=1.5)]),
 dict(d=6, mus='end', el=[T('DECISION NEEDED', 26, 'medium', y=-100, color=MUTE, track=16, t0=.3), T('Approve the 4.3 plan.', 76, 'demi', y=-6, t0=.6),
   T('BRIEF   ·   PROTOTYPE   ·   EVIDENCE', 22, 'medium', y=100, color=MUTE, track=12, t0=1.4)]),
]
STARTS = np.cumsum([0] + [s['d'] for s in SCENES]).tolist()
TOTAL = STARTS[-1]; NFRAMES = int(round(TOTAL * FPS))

# ---------------- visuals ----------------
_cache = {}
def font(name, size):
    if (name, size) not in _cache:
        p, i = FONTS[name]; _cache[(name, size)] = ImageFont.truetype(p, size, index=i)
    return _cache[(name, size)]

def text_mask(e):
    size = e['size']
    while True:
        f = font(e['font'], size); chars = list(e['text']); tr = e['track']
        widths = [f.getlength(c) for c in chars]; tw = int(sum(widths) + tr * (len(chars) - 1)) + 8
        if tw <= 1700 or size < 16: break
        size = int(size * 1700 / tw)
    asc, desc = f.getmetrics(); m = Image.new('L', (tw, asc + desc + 8), 0); d = ImageDraw.Draw(m); x = 4
    for c, w in zip(chars, widths): d.text((x, 4), c, font=f, fill=255); x += w + tr
    bb = m.getbbox() or (0, 0, 1, 1); return m.crop((bb[0], 0, bb[2], m.height))

def metal_fill(h):
    stops = [(0, (255, 255, 255)), (.36, (205, 214, 232)), (.52, (100, 108, 128)), (.64, (232, 237, 246)), (1, (255, 122, 52))]
    ys = np.linspace(0, 1, h); col = np.zeros((h, 3))
    for c in range(3): col[:, c] = np.interp(ys, [s[0] for s in stops], [s[1][c] for s in stops])
    return col

def asset(e):
    key = id(e)
    if key in _cache: return _cache[key]
    if e['k'] == 'r':
        a = dict(img=Image.new('RGBA', (e['w'], e['h']), e['color'] + (e['alpha'],)), glow=None, mask=None)
    elif e['k'] == 'i':
        src = Image.open(os.path.join(SHOTS, e['name'] + '.png')).convert('RGB')
        w = e['w']; h = int(w * src.height / src.width); im = src.resize((w, h), Image.LANCZOS)
        pad = 50; canvas = Image.new('RGBA', (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
        glow = Image.new('L', canvas.size, 0); ImageDraw.Draw(glow).rounded_rectangle((pad, pad, pad + w, pad + h), 14, fill=150)
        glow = glow.filter(ImageFilter.GaussianBlur(22))
        gl = Image.new('RGBA', canvas.size, (110, 150, 255, 0)); gl.putalpha(glow); canvas.alpha_composite(gl)
        mask = Image.new('L', (w, h), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, w - 1, h - 1), 12, fill=255)
        imr = im.convert('RGBA'); imr.putalpha(mask); canvas.alpha_composite(imr, (pad, pad))
        ImageDraw.Draw(canvas).rounded_rectangle((pad, pad, pad + w - 1, pad + h - 1), 12, outline=(200, 212, 240, 200), width=2)
        a = dict(img=canvas, glow=None, mask=None)
    else:
        m = text_mask(e); mh, mw = m.height, m.width
        if e['metal']:
            bb = m.getbbox(); top, bot = bb[1], bb[3]
            col = np.zeros((mh, 3)); col[top:bot] = metal_fill(bot - top); col[:top] = col[top]; col[bot:] = col[bot - 1]
            rgb = np.repeat(col[:, None, :], mw, 1).astype(np.uint8)
        else:
            rgb = np.zeros((mh, mw, 3), np.uint8); rgb[:] = e['color']
        img = Image.fromarray(np.dstack([rgb, np.array(m)]), 'RGBA'); glow = None
        if e['glow']:
            pad = 60; g = Image.new('L', (mw + 2 * pad, mh + 2 * pad), 0); g.paste(m, (pad, pad)); g = g.filter(ImageFilter.GaussianBlur(26))
            tint = HOT if e['color'] == HOT else EMBER; ga = np.array(g).astype(np.float32) * .75
            glow = Image.fromarray(np.dstack([np.full(ga.shape + (3,), tint, np.uint8), ga.clip(0, 255).astype(np.uint8)]), 'RGBA')
        a = dict(img=img, glow=glow, mask=True)
    _cache[key] = a; return a

def background():
    if 'bg' not in _cache:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        v = np.clip(1 - np.sqrt(((xx - W / 2) / (W * .62)) ** 2 + ((yy - H / 2) / (CH * .75)) ** 2), 0, 1) ** 1.6
        bg = np.zeros((H, W, 3), np.float32); bg[..., 0] = 3 + 12 * v; bg[..., 1] = 4 + 16 * v; bg[..., 2] = 8 + 30 * v; _cache['bg'] = bg
    return _cache['bg']
def grain(fi):
    k = ('g', fi % 8)
    if k not in _cache: _cache[k] = np.random.default_rng(fi % 8).normal(0, 5.5, (H, W, 1)).astype(np.float32)
    return _cache[k]
rng0 = random.Random(7)
EMBERS = [(rng0.random() * W, rng0.random() * H, rng0.uniform(.6, 2.6), rng0.uniform(18, 60), rng0.uniform(.25, .8), rng0.random() * 6.28) for _ in range(90)]
def flare(y, s):
    if 'flare' not in _cache:
        yy = np.arange(H, dtype=np.float32)[:, None]; xx = np.arange(W, dtype=np.float32)[None, :]
        core = np.exp(-((yy - H / 2) / 3.2) ** 2) * np.exp(-((xx - W / 2) / (W * .42)) ** 2)
        halo = np.exp(-((yy - H / 2) / 26) ** 2) * np.exp(-((xx - W / 2) / (W * .25)) ** 2) * .35
        f = np.zeros((H, W, 3), np.float32); f[..., 0] = core * 230 + halo * 120; f[..., 1] = core * 240 + halo * 160; f[..., 2] = core * 255 + halo * 255
        _cache['flare'] = f
    return np.roll(_cache['flare'], int(y), axis=0) * s
def scene_at(t):
    for i in range(len(SCENES)):
        if STARTS[i] <= t < STARTS[i + 1]: return i, t - STARTS[i]
    return len(SCENES) - 1, SCENES[-1]['d'] - 1e-3
def ease(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3
def starts_with_hit(sc): return any(h[0] == 0 for h in sc.get('hits', [])) or bool(sc.get('whoosh') and sc['whoosh'][0] == 0)

def render(fi):
    t = fi / FPS; si, lt = scene_at(t); sc = SCENES[si]; d = sc['d']
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0)); hit_y = 0
    for e in sc['el']:
        if lt < e['t0'] or (e['t1'] is not None and lt >= e['t1']): continue
        a = asset(e); el = lt - e['t0']; dx = 0; dy = 0
        if e['anim'] == 'cut': p = ease(el / .3); op = min(1, el / .1); s_ = 1.25 - .25 * p
        elif e['anim'] == 'slide':
            p = ease(el / .35); op = min(1, el / .15); s_ = 1.0 + .03 * min(el / 1.5, 1); dx = 140 * (1 - p)
        else: p = ease(el / .7); op = p; s_ = 1; dy = 14 * (1 - p)
        img = a['img']
        if e.get('sweep') and .35 < el < 2.4:
            arr = np.array(img).astype(np.float32); w = arr.shape[1]; c = (-.25 + 1.5 * (el - .35) / 2.05) * w
            band = np.exp(-((np.arange(w, dtype=np.float32) - c) / (w * .07)) ** 2)[None, :] * .85
            arr[..., :3] += (255 - arr[..., :3]) * band[..., None]; img = Image.fromarray(arr.clip(0, 255).astype(np.uint8), 'RGBA')
        if s_ != 1: img = img.resize((max(1, int(img.width * s_)), max(1, int(img.height * s_))), Image.BILINEAR)
        if op < 1:
            al = img.getchannel('A').point(lambda v, o=op: int(v * o)); img = img.copy(); img.putalpha(al)
        cx = W / 2 + e['x'] + dx; cy = H / 2 + e['y'] + dy
        x0 = int(cx - img.width / 2) if e['align'] == 'center' else int(W / 2 + e['x']); y0 = int(cy - img.height / 2)
        if a['glow'] is not None:
            g = a['glow']; pulse = .55 + .45 * math.exp(-el * 1.6)
            if s_ != 1: g = g.resize((max(1, int(g.width * s_)), max(1, int(g.height * s_))), Image.BILINEAR)
            ga = g.getchannel('A').point(lambda v, o=op * pulse: int(v * o)); g = g.copy(); g.putalpha(ga)
            layer.alpha_composite(g, (int(cx - g.width / 2), int(cy - g.height / 2)))
        layer.alpha_composite(img, (x0, y0))
        if e['k'] == 't' and e['size'] >= 110: hit_y = e['y']
    s = 1 + .06 * (lt / d)
    big = layer.resize((int(W * s), int(H * s)), Image.BILINEAR); ox, oy = (big.width - W) // 2, (big.height - H) // 2
    layer = big.crop((ox, oy, ox + W, oy + H))
    frame = background().copy(); la = np.array(layer).astype(np.float32); al = la[..., 3:4] / 255
    frame = frame * (1 - al) + la[..., :3] * al
    em = Image.new('L', (W, H), 0); ed = ImageDraw.Draw(em)
    for (x0, y0, r, v, a_, ph) in EMBERS:
        y = (y0 - v * t) % H; x = x0 + 14 * math.sin(t * .6 + ph); ed.ellipse((x - r, y - r, x + r, y + r), fill=int(255 * a_))
    frame += np.array(em.filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32)[..., None] / 255 * np.array([255, 140, 70], np.float32) * .55
    for (ht, kind) in sc.get('hits', []):
        dt = lt - ht
        if 0 <= dt < 1.2:
            amp = {'mid': .55, 'big': .8, 'huge': 1.0}[kind]
            if dt < .35: frame += (255 - frame) * (amp * .8 * (1 - dt / .35))
            frame += flare(hit_y, amp * math.exp(-dt * 3.2))
    for wt in sc.get('whoosh', []):
        dt = lt - wt
        if 0 <= dt < .18: frame += (255 - frame) * (.22 * (1 - dt / .18))
    fade = 1.0
    if si > 0 and not starts_with_hit(sc): fade = min(fade, ease(lt / .45))
    if si == 0: fade = min(fade, lt / 1.0)
    nxt = SCENES[si + 1] if si + 1 < len(SCENES) else None
    if nxt is None: fade = min(fade, (d - lt) / 1.8)
    elif not starts_with_hit(nxt): fade = min(fade, (d - lt) / .35)
    frame *= max(0.0, min(1.0, fade)); frame += grain(fi); frame[:BAR] = 0; frame[H - BAR:] = 0
    Image.fromarray(frame.clip(0, 255).astype(np.uint8), 'RGB').save(os.path.join(OUT, f'{fi:05d}.jpg'), quality=93)
    return fi

# ---------------- score ----------------
SR = 48000; BPM = 120; BEAT = 60 / BPM; BARLEN = 4 * BEAT
mf = lambda m: 440 * 2 ** ((m - 69) / 12)
CHORDS = {'Dm': [38, 41, 45], 'Bb': [34, 38, 41], 'F': [41, 45, 48], 'C': [36, 40, 43], 'D': [38, 42, 45], 'G': [43, 47, 50], 'A': [45, 49, 52]}
PROG = {'intro': ['Dm', 'Dm', 'Bb', 'Bb'], 'tension': ['Dm', 'Bb', 'Dm', 'C'], 'build': ['Dm', 'Bb', 'F', 'C'],
        'action': ['Dm', 'Bb', 'F', 'C'], 'quiet': ['Bb', 'F', 'Dm', 'C'], 'stop': ['Dm'], 'hero': ['Bb', 'C', 'D', 'D'],
        'title': ['D'], 'end': ['D']}
rng = np.random.default_rng(3)

def env_adsr(n, att, rel, sus=1.0, dec=0.0):
    e = np.ones(n, np.float32) * sus; a = max(1, int(att * SR)); r = max(1, int(rel * SR))
    e[:a] = np.linspace(0, 1, a)[:n] if a <= n else np.linspace(0, 1, n)
    if dec: d = int(dec * SR); e[a:a + d] = np.linspace(1, sus, len(e[a:a + d]))
    if r < n: e[-r:] *= np.linspace(1, 0, r)
    return e
def saw(f, dur, bright=6.0, detune=0.0):
    n = int(dur * SR); t = np.arange(n, dtype=np.float32) / SR; Hm = max(1, min(24, int(9000 / f)))
    k = np.arange(1, Hm + 1, dtype=np.float32)[:, None]; w = (np.exp(-(k - 1) / bright) / k)
    sig = (np.sin(2 * np.pi * k * f * (1 + detune) * t[None, :]) * w).sum(0)
    return sig / w.sum()
def noise(n): return rng.normal(0, 1, n).astype(np.float32)
def smooth(x, k): return np.convolve(x, np.ones(k, np.float32) / k, 'same')

def soundtrack(path):
    n = int((TOTAL + 4) * SR); dry = np.zeros((n, 2), np.float32); wet = np.zeros((n, 2), np.float32)
    def add(sig, at, pan=.5, g=1.0, send=.3):
        i0 = int(at * SR); i1 = min(n, i0 + len(sig)); s = sig[:i1 - i0] * g
        L, Rr = math.cos(pan * math.pi / 2) * 1.41, math.sin(pan * math.pi / 2) * 1.41
        dry[i0:i1, 0] += s * L * (1 - send * .5); dry[i0:i1, 1] += s * Rr * (1 - send * .5)
        wet[i0:i1, 0] += s * L * send; wet[i0:i1, 1] += s * Rr * send
    def section(t):
        si, _ = scene_at(min(t, TOTAL - 1e-3)); return SCENES[si]['mus'], si
    # instruments
    def strings_pulse(m, at, g, bright): add(saw(mf(m), .16, bright) * np.exp(-np.arange(int(.16 * SR)) / SR * 16).astype(np.float32), at, pan=.35 + .3 * rng.random(), g=g, send=.25)
    def brass(ms, at, dur, g, bright=5.0):
        for k, m in enumerate(ms):
            for dt in (-.004, .004):
                s = saw(mf(m), dur + .3, bright, dt) * env_adsr(int((dur + .3) * SR), .09, .35, .85, .15)
                add(s, at, pan=.3 + .4 * (k / max(1, len(ms) - 1)), g=g / len(ms), send=.45)
    def choir(ms, at, dur, g):
        for m in ms:
            nn = int((dur + .6) * SR); t = np.arange(nn) / SR
            s = sum(np.sin(2 * np.pi * mf(m) * (1 + dt) * t) for dt in (-.006, 0, .006)) / 3 + .3 * np.sin(2 * np.pi * mf(m) * 2 * t)
            add((s * env_adsr(nn, .5, .6)).astype(np.float32), at, pan=.5, g=g / len(ms), send=.7)
    def taiko(at, g):
        L = int(.7 * SR); t = np.arange(L) / SR; f = 52 + 40 * np.exp(-t * 30)
        s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7) + smooth(noise(L), 30) * np.exp(-t * 40) * 1.5
        add(s.astype(np.float32), at, pan=.5, g=g, send=.35)
    def snare(at, g):
        L = int(.3 * SR); t = np.arange(L) / SR; nz = noise(L); hp = nz - smooth(nz, 6)
        s = hp * np.exp(-t * 20) * .9 + np.sin(2 * np.pi * 185 * t) * np.exp(-t * 30) * .5
        add(s.astype(np.float32), at, pan=.55, g=g, send=.4)
    def swell(end, dur, g):
        L = int(dur * SR); t = np.arange(L) / SR; nz = noise(L); hp = nz - smooth(nz, 4)
        add((hp * (t / dur) ** 3).astype(np.float32), end - dur, pan=.5, g=g, send=.5)
    def boom(at, amp):
        L = int(3.2 * SR); tt = np.arange(L) / SR; f = 30 + 95 * np.exp(-tt * 5)
        s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 1.3) * .95 + smooth(noise(L), 24) * np.exp(-tt * 6) * .9
        add(s.astype(np.float32) * amp, at, pan=.5, send=.5)
    def whoosh(at):
        L = int(.45 * SR); t = np.arange(L) / SR; nz = noise(L); hp = nz - smooth(nz, 3)
        add((hp * np.sin(np.pi * np.clip(t / .45, 0, 1)) ** 2 * .35).astype(np.float32), at - .2, pan=.5, send=.3)
    def bell(at):
        L = int(4 * SR); tt = np.arange(L) / SR
        s = sum(np.sin(2 * np.pi * f * tt) * a * np.exp(-tt * dc) for f, a, dc in [(587.3, .16, 1.0), (880, .08, 1.4), (1174.7, .04, 2.0)])
        add(s.astype(np.float32), at, send=.7)
    def timpani_roll(at, dur, g):
        k = 0
        while k * .0625 < dur: taiko(at + k * .0625, g * (k * .0625 / dur) ** 1.5 * .55); k += 1
    # bar loop
    nbars = int(math.ceil(TOTAL / BARLEN))
    counters = {}
    for b in range(nbars):
        tb = b * BARLEN; sec, si = section(tb + .01); idx = counters.get(sec, 0); counters[sec] = idx + 1
        ch = CHORDS[PROG[sec][idx % len(PROG[sec])]]; root = ch[0]
        if sec == 'intro':
            choir([m + 12 for m in ch], tb, BARLEN, .22)
            for q in range(4): strings_pulse(root - 12, tb + q * BEAT, .25, 3)
            if b % 2 == 0: taiko(tb, .5)
        elif sec == 'tension':
            choir([m + 12 for m in ch], tb, BARLEN, .2)
            for e8 in range(8): strings_pulse(root + (12 if e8 % 4 == 2 else 0), tb + e8 * BEAT / 2, .35, 4)
            taiko(tb, .75); taiko(tb + 2 * BEAT, .55)
        elif sec == 'build':
            prog = (tb - STARTS[[i for i, s in enumerate(SCENES) if s['mus'] == 'build'][0]]) / 8
            choir([m + 12 for m in ch], tb, BARLEN, .25)
            for s16 in range(16): strings_pulse(root + [0, 0, 12, 0, 7, 0, 12, 0][s16 % 8], tb + s16 * BEAT / 4, .28 + .2 * prog, 3 + 5 * prog)
            for q in range(4): taiko(tb + q * BEAT, .4 + .4 * prog)
        elif sec in ('action', 'hero'):
            hero = sec == 'hero'
            for s16 in range(16): strings_pulse(root + [0, 0, 12, 0, 7, 0, 12, 0][s16 % 8], tb + s16 * BEAT / 4, .42, 8)
            brass([m + 12 for m in ch] + [root + 24], tb, BARLEN, .55 if hero else .42, 7 if hero else 5)
            choir([m + 24 for m in ch], tb, BARLEN, .14)
            for (bt, gg) in [(0, 1.0), (.75, .5), (1.0, .7), (2.0, .9), (2.75, .5), (3.0, .7), (3.5, .6)]: taiko(tb + bt * BEAT, gg * .85)
            snare(tb + BEAT, .55); snare(tb + 3 * BEAT, .55)
            if hero:  # heroic rising motif in D major
                motif = [(0, 57, 1), (1, 62, 1), (2, 64, .5), (2.5, 66, .5), (3, 69, 1)] if idx % 2 == 0 else [(0, 69, 1.5), (1.5, 66, .5), (2, 67, 1), (3, 69, 1)]
                for (bt, m, ln) in motif:
                    s = saw(mf(m), ln * BEAT + .25, 9) * env_adsr(int((ln * BEAT + .25) * SR), .04, .2, .9, .08)
                    add(s, tb + bt * BEAT, pan=.5, g=.38, send=.5)
        elif sec == 'quiet':
            choir([m + 12 for m in ch], tb, BARLEN, .2)
        elif sec == 'stop':
            choir([m + 12 for m in ch], tb, BARLEN, .25)
        elif sec == 'title':
            if tb == STARTS[[i for i, s in enumerate(SCENES) if s['mus'] == 'title'][0]]:
                brass([50, 54, 57, 62, 66], tb, 5.5, .9, 8); choir([62, 66, 69, 74], tb, 5.5, .35)
                for q in range(0, 8, 2): taiko(tb + q * BEAT, .9 - q * .08)
        elif sec == 'end':
            if tb == STARTS[-2]:
                choir([50, 57, 62, 66, 69], tb, 5.5, .4); brass([38, 45, 50], tb, 5.0, .35, 3)
    # events per scene
    amps = {'mid': .6, 'big': .9, 'huge': 1.2}
    for i, s in enumerate(SCENES):
        st = STARTS[i]
        for ht, kind in s.get('hits', []):
            boom(st + ht, amps[kind])
            if kind in ('big', 'huge'): swell(st + ht, .9 if kind == 'big' else 1.8, .22 if kind == 'big' else .3)
        for tk in s.get('ticks', []): taiko(st + tk, .7); snare(st + tk, .25)
        for w in s.get('whoosh', []): whoosh(st + w)
        if s.get('quiet'): bell(st + .5); bell(st + 3.5)
        if s.get('riser'):
            nx = STARTS[i + 1]; swell(nx, 3.0, .35); timpani_roll(nx - 2.0, 2.0, 1.0)
        if s.get('riser_in'): timpani_roll(st - 2.0, 2.0, 1.0)
    # reverb: decaying noise impulse, separate per side, FFT convolution
    irn = int(2.4 * SR); ti = np.arange(irn) / SR
    for c in range(2):
        ir = noise(irn) * np.exp(-ti / .55).astype(np.float32); ir = smooth(ir, 3); ir /= np.sqrt((ir ** 2).sum()) * 2.2
        N = 1 << int(math.ceil(math.log2(n + irn)))
        wet[:, c] = np.fft.irfft(np.fft.rfft(wet[:, c], N) * np.fft.rfft(ir, N), N)[:n]
    mix = dry + wet
    fadeout = np.clip((TOTAL + .4 - np.arange(n) / SR) / 4.0, 0, 1)[:, None]; mix *= fadeout
    mix = mix / (np.abs(mix).max() + 1e-9) * 1.6; mix = np.tanh(mix) * .92
    mix = mix[:int(TOTAL * SR)]
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); what = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if what in ('audio', 'all'): soundtrack(os.path.join(HERE, 'audio2.wav')); print('audio done', TOTAL, flush=True)
    if what in ('frames', 'all'):
        frames = list(range(NFRAMES)) if len(sys.argv) < 3 else [int(x) for x in sys.argv[2].split(',')]
        with Pool(9) as p:
            for k, _ in enumerate(p.imap_unordered(render, frames, chunksize=8)):
                if k % 400 == 0: print('frame', k, '/', len(frames), flush=True)
        print('frames done', NFRAMES)
