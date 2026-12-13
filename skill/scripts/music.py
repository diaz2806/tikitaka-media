import numpy as np
SR = 44100
rng = np.random.default_rng(7)

def env(n, a=0.005, d=6.0):
    t = np.arange(n)/SR
    e = np.exp(-t*d)
    na = max(1, int(a*SR)); e[:na] *= np.linspace(0, 1, na)
    return e

def add(buf, x, pos):
    p = int(pos*SR)
    if p >= len(buf): return
    x = x[:len(buf)-p]; buf[p:p+len(x)] += x

def marimba(f, dur=0.5, v=1.0):
    n = int(dur*SR); t = np.arange(n)/SR
    x = np.sin(2*np.pi*f*t)*env(n, 0.002, 7) + 0.35*np.sin(2*np.pi*f*4*t)*env(n, 0.001, 30)
    return x*v

def pluck(f, dur=0.6, v=1.0):  # Karplus-Strong ukulele-ish
    n = int(dur*SR); p = max(2, int(SR/f))
    buf = rng.uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]
        buf[i % p] = 0.5*(buf[i % p] + buf[(i+1) % p])*0.996
    return out*v*env(n, 0.001, 2.5)

def kick(v=1.0):
    n = int(0.25*SR); t = np.arange(n)/SR
    return np.sin(2*np.pi*np.cumsum(45+110*np.exp(-t*35))/SR)*np.exp(-t*14)*v

def noise_hit(dur, decay, v, smooth=1):
    n = int(dur*SR); x = rng.standard_normal(n)
    if smooth > 1: x = np.convolve(x, np.ones(smooth)/smooth, 'same')
    x = x - np.convolve(x, np.ones(8)/8, 'same')  # crude highpass
    return x*np.exp(-np.arange(n)/SR*decay)*v

def N(name):
    notes = {'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
    o = int(name[-1]); return 440*2**((notes[name[0]] + 12*(o-4) - 9)/12)

def style_a(T):
    """Marimba bouncy, 118 bpm, swing."""
    bpm = 118; b = 60/bpm; buf = np.zeros(int(T*SR)+SR)
    prog = [['C4','E4','G4'], ['A3','C4','E4'], ['F3','A3','C4'], ['G3','B3','D4']]
    mel = ['G5','E5','G5','A5', 'C6','A5','G5','E5', 'D5','E5','G5','E5', 'D5','C5','D5', None]
    bass = ['C3','A2','F2','G2']
    k = 0
    while k*b < T:
        bar = (k//4) % 4
        if k % 2 == 0: add(buf, kick(0.7), k*b)
        if k % 4 in (1, 3): add(buf, noise_hit(0.12, 30, 0.25, 2), k*b)  # clap
        add(buf, noise_hit(0.04, 120, 0.08), (k+0.58)*b)  # swung shaker
        add(buf, marimba(N(bass[bar]), b*0.9, 0.55), k*b)
        for h in range(2):
            m = mel[(k*2+h) % 16]
            if m: add(buf, marimba(N(m), b*0.6, 0.32), (k + h*0.58)*b)
        if k % 2 == 1:
            for nn in prog[bar]: add(buf, marimba(N(nn), b*0.5, 0.12), (k+0.58)*b)
        k += 1
    return buf

def style_b(T):
    """Ukulele strum, 100 bpm, chill-happy."""
    bpm = 100; b = 60/bpm; buf = np.zeros(int(T*SR)+SR)
    prog = [['C4','E4','G4','C5'], ['G3','D4','G4','B4'], ['A3','E4','A4','C5'], ['F3','C4','F4','A4']]
    pattern = [0, 0.5, 1.5, 2, 2.5, 3.5]
    pcache = {}
    k = 0
    while k*b*4 < T:
        ch = prog[k % 4]
        for j, off in enumerate(pattern):
            for i, nn in enumerate(ch if j % 2 == 0 else ch[::-1]):
                key = nn
                if key not in pcache: pcache[key] = pluck(N(nn), 0.7, 0.22)
                add(buf, pcache[key], (k*4 + off)*b + i*0.012)
        for q in range(4):
            if q in (0, 2): add(buf, kick(0.55), (k*4+q)*b)
            add(buf, noise_hit(0.05, 90, 0.07), (k*4+q+0.5)*b)
            if q in (1, 3): add(buf, noise_hit(0.1, 35, 0.18, 2), (k*4+q)*b)
        k += 1
    return buf

def master(x, T):
    x = x[:int(T*SR)]
    fl = int(1.0*SR); x[-fl:] *= np.linspace(1, 0, fl)
    return x/np.max(np.abs(x))
