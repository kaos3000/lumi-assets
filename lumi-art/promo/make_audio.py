"""Audio original sintetizado: pad + destellos (sin música con derechos)."""
import json, wave, numpy as np
SR = 44100
ev = json.load(open('/workspace/lumi-art/promo/work/events.json'))
DUR = ev['dur']; N = int(DUR * SR) + 1
rng = np.random.default_rng(7)
L = np.zeros(N); R = np.zeros(N)
def hz(m): return 440 * 2 ** ((m - 69) / 12)
t_all = np.arange(N) / SR

# --- pad por secciones ---
times = [e[0] for e in ev['events'] if e[1] in ('level', 'reveal', 'end')]
CH = {'Am': [45, 57, 60, 64, 71], 'F': [41, 53, 57, 60, 67], 'C': [36, 48, 55, 60, 64], 'G': [43, 55, 59, 62, 69],
      'Cbig': [36, 48, 55, 60, 64, 67, 72, 74], 'Am2': [45, 52, 57, 60, 64]}
seq = ['Am2', 'F', 'C', 'Am', 'F', 'G', 'Cbig', 'Cbig']
bounds = [0.0] + times + [DUR]
for i, name in enumerate(seq[:len(bounds) - 1]):
    a, b = bounds[i], bounds[i + 1]
    s0 = max(0, int((a - 0.6) * SR)); s1 = min(N, int((b + 0.8) * SR))
    tt = t_all[s0:s1] - a
    env = np.clip((tt + 0.6) / 1.2, 0, 1) * np.clip((b + 0.8 - (tt + a)) / 1.0, 0, 1)
    if i == 0: env = np.clip(tt / 2.0, 0, 1) * np.clip((b + 0.8 - (tt + a)) / 1.0, 0, 1)
    sig_l = np.zeros_like(tt); sig_r = np.zeros_like(tt)
    for j, m in enumerate(CH[name]):
        f = hz(m); amp = (0.9 if j == 0 else 0.5) / len(CH[name])
        for k, det in enumerate((-0.0018, 0.0, 0.0021)):
            ph = rng.uniform(0, 6.28)
            v = (np.sin(2 * np.pi * f * (1 + det) * tt + ph) + 0.28 * np.sin(4 * np.pi * f * (1 + det) * tt + ph) + 0.1 * np.sin(6 * np.pi * f * (1 + det) * tt))
            trem = 0.85 + 0.15 * np.sin(2 * np.pi * (0.13 + 0.05 * j) * tt + k)
            pan = 0.5 + 0.35 * np.sin(j * 1.7 + k)
            sig_l += v * trem * amp * (1 - pan) ; sig_r += v * trem * amp * pan
    L[s0:s1] += sig_l * env * 0.55; R[s0:s1] += sig_r * env * 0.55

# --- destellos ---
def bell(t0, m, vol=0.35, pan=0.5, dec=2.2):
    s0 = int(t0 * SR); n = min(N - s0, int(2.5 * SR))
    if n <= 0: return
    tt = np.arange(n) / SR; f = hz(m)
    v = (np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(2 * np.pi * f * 2.76 * tt) * np.exp(-tt * 5) + 0.18 * np.sin(2 * np.pi * f * 5.4 * tt) * np.exp(-tt * 9))
    v *= np.exp(-tt * dec) * np.clip(tt / 0.004, 0, 1) * vol
    L[s0:s0 + n] += v * (1 - pan); R[s0:s0 + n] += v * pan
def swell(t0, dur, vol=0.25, lo=300, hi=5000):
    s0 = max(0, int((t0 - dur) * SR)); n = int((dur + 0.4) * SR); n = min(n, N - s0)
    x = rng.standard_normal(n); X = np.fft.rfft(x); fr = np.fft.rfftfreq(n, 1 / SR)
    X[(fr < lo) | (fr > hi)] = 0; X /= np.maximum(1, fr / 1500) ** 0.7; x = np.fft.irfft(X, n)
    x /= np.abs(x).max() + 1e-9
    tt = np.arange(n) / SR; env = np.clip(tt / dur, 0, 1) ** 2 * np.exp(-np.clip(tt - dur, 0, None) * 8)
    L[s0:s0 + n] += x * env * vol; R[s0:s0 + n] += np.roll(x, 200) * env * vol

PENTA = [69, 72, 74, 76, 79, 81, 84, 86, 88]
ci = 0
for t, kind in ev['events']:
    if kind == 'spark':
        bell(t, 81, 0.22, 0.6, 1.4); bell(t + 0.12, 88, 0.14, 0.4, 1.6)
    elif kind == 'level':
        swell(t + 0.1, 0.35, 0.06, 800, 6000)
    elif kind == 'close':
        base = ci % 4; ci += 1
        for j, m in enumerate(PENTA[base:base + 3]): bell(t + j * 0.07, m, 0.26, 0.3 + 0.2 * j, 2.4)
    elif kind == 'win':
        swell(t, 0.25, 0.12, 500, 8000)
        for j, m in enumerate([72, 76, 79, 84, 88, 91, 96]): bell(t + 0.05 + j * 0.08, m, 0.24, 0.2 + 0.1 * j, 1.8)
    elif kind == 'reveal':
        swell(t + 0.6, 0.6, 0.10, 200, 4000)
        bell(t + 0.15, 48, 0.35, 0.5, 0.8); bell(t + 0.15, 60, 0.25, 0.5, 1.0)
    elif kind == 'end':
        for j, m in enumerate([60, 64, 67, 72]): bell(t + 0.5 + j * 0.16, m + 12, 0.18, 0.35 + 0.1 * j, 1.2)
        bell(t + 1.3, 84, 0.16, 0.5, 1.0)

# --- reverb ---
def reverb(x, sec=2.4, wet=0.32):
    n = int(sec * SR); ir = rng.standard_normal(n) * np.exp(-np.arange(n) / SR * 3.2); ir /= np.sqrt((ir ** 2).sum())
    m = len(x) + n; F = 1 << (m - 1).bit_length()
    y = np.fft.irfft(np.fft.rfft(x, F) * np.fft.rfft(ir, F), F)[:len(x)]
    return x * (1 - wet) + y * wet * 1.6
L = reverb(L); R = reverb(R)
fade = np.clip((DUR - t_all) / 0.9, 0, 1); L *= fade; R *= fade
pk = max(np.abs(L).max(), np.abs(R).max()); g = 0.7 / pk
st = np.stack([L * g, R * g], 1)
pcm = (np.clip(st, -1, 1) * 32767).astype('<i2')
with wave.open('/workspace/lumi-art/promo/work/audio.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('audio', DUR)
