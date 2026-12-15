"""Membuat gambar laporan dari hasil simulasi.
python3 gambar_laporan.py <folder data/simulasi> <folder report/figures>"""
import sys, json
import numpy as np
from scipy import signal
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
D, O = sys.argv[1], sys.argv[2]
plt.rcParams.update({'font.family': 'DejaVu Serif', 'font.size': 9, 'axes.spines.top': False, 'axes.spines.right': False})
C1, C2, G = '#d46a00', '#6a3d9a', '#9e9e9e'
R = json.load(open(f'{D}/hasil_simulasi.json'))

# ---------- Gambar 1.1 blok diagram ----------
fig, ax = plt.subplots(figsize=(7.2, 2.7), dpi=200); ax.axis('off'); ax.set_xlim(-1, 100); ax.set_ylim(-1, 36)
def box(x, y, w, h, t, fc='#f3f3f3'):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.4', fc=fc, ec='#333', lw=0.8))
    ax.text(x + w / 2, y + h / 2, t, ha='center', va='center', fontsize=6.1)
def arr(p, q): ax.add_patch(FancyArrowPatch(p, q, arrowstyle='-|>', mutation_scale=8, lw=0.8, color='#333'))
for i, (y, nm, site, col) in enumerate([(24, 'CH1', 'jari tangan', C1), (6, 'CH2', 'jari kaki', C2)]):
    box(0, y, 11, 8, f'LED IR +\nphotodiode\n({site})', fc='#fff')
    box(15, y, 12, 8, 'TIA\n100 kΩ ∥\n100 nF')
    box(31, y, 15, 8, 'Band-pass aktif\n0,37–10,5 Hz, ×98')
    box(50, y, 12, 8, 'Level shift\n1,65 V +\nproteksi')
    for a, c in [(11, 15), (27, 31), (46, 50)]: arr((a + 0.5, y + 4), (c - 0.5, y + 4))
    arr((62.5, y + 4), (65.5, 17.5 if i == 0 else 14.5))
    ax.text(0, y + 9.4, nm, color=col, fontsize=8, fontweight='bold')
box(66, 12, 11, 8, 'ESP32\nADC 12 bit\n500 Hz/kanal')
box(81, 12, 18, 8, 'Laptop (Python)\nfilter → foot → Δt\n→ PWV = ΔL/Δt → GUI')
arr((77.5, 16), (80.5, 16)); ax.text(79, 17.3, 'USB', ha='center', fontsize=6.5)
box(81, 26, 18, 6, 'Input ΔL (cm)\nlewat keyboard', fc='#fff'); arr((90, 25.5), (90, 20.5))
box(35, -0.5, 24, 3.6, 'Catu ±9 V (2× baterai 9 V)', fc='#fff')
fig.savefig(f'{O}/gbr1_1_blok_diagram.png', bbox_inches='tight'); plt.close(fig)

# ---------- Gambar 1.3 Bode (nominal + Monte Carlo toleransi) ----------
NOM = dict(Rf1=100e3, Cf1=100e-9, Cin=10e-6, Rb=100e3, Rf2=100e3, Cf2=100e-9, Rg=1e3, Cc=10e-6, Rbias=50e3)
TOL = dict(Rf1=.05, Cf1=.10, Cin=.20, Rb=.05, Rf2=.05, Cf2=.10, Rg=.05, Cc=.20, Rbias=.05)
def tf(p):
    n, d = [1.0], [p['Rf1'] * p['Cf1'], 1.0]
    t = p['Cin'] * p['Rb']; n = np.polymul(n, [t, 0]); d = np.polymul(d, [t, 1])
    tau = p['Rf2'] * p['Cf2']; n = np.polymul(n, [p['Rg'] * tau, p['Rg'] + p['Rf2']]); d = np.polymul(d, [p['Rg'] * tau, p['Rg']])
    t = p['Cc'] * p['Rbias']; n = np.polymul(n, [t, 0]); d = np.polymul(d, [t, 1]); return n, d
f = np.logspace(-2, 2.5, 500); w = 2 * np.pi * f
rng = np.random.default_rng(3)
fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.4, 4.0), dpi=200, sharex=True)
for _ in range(60):
    p = {k: v * (1 + rng.uniform(-TOL[k], TOL[k])) for k, v in NOM.items()}
    _, h = signal.freqs(*tf(p), worN=w)
    a1.semilogx(f, 20 * np.log10(abs(h)), color=G, lw=0.4, alpha=0.5); a2.semilogx(f, np.degrees(np.angle(h)), color=G, lw=0.4, alpha=0.5)
_, h = signal.freqs(*tf(NOM), worN=w)
a1.semilogx(f, 20 * np.log10(abs(h)), color='k', lw=1.4, label='nominal'); a2.semilogx(f, np.degrees(np.angle(h)), color='k', lw=1.4)
a1.plot([], [], color=G, lw=1, label='60 variasi toleransi komponen')
for a in (a1, a2):
    a.axvspan(0.8, 3, color='#e8f1fb', zorder=0); a.grid(True, which='both', lw=0.3, alpha=0.5)
a1.text(1.5, 12, 'pita\nHR', ha='center', fontsize=7, color='#3a6ea5')
a1.set_ylabel('Magnitudo (dB)'); a1.set_ylim(0, 45); a1.legend(frameon=False, fontsize=7, loc='lower center')
a2.set_ylabel('Fasa (°)'); a2.set_xlabel('Frekuensi (Hz)'); a2.set_ylim(-200, 200)
fig.tight_layout(); fig.savefig(f'{O}/gbr1_3_bode.png', bbox_inches='tight'); plt.close(fig)

# ---------- Gambar 2.2 diagram alir algoritma ----------
steps = ['Data ADC\nCH1, CH2\n500 Hz', 'Filter\nButterworth\n0,5–10 Hz\nzero-phase', 'Deteksi\npuncak dan\nlembah', 'Foot:\nperpotongan\ntangen', 'Pasangkan\nfoot CH1\n→ CH2', 'Tolak outlier\nmedian±3MAD\n− bias K3', 'PWV = ΔL/Δt\nHR dari\ninterval\npuncak']
fig, ax = plt.subplots(figsize=(7.2, 1.45), dpi=200); ax.axis('off'); ax.set_xlim(0, 7 * 14.3); ax.set_ylim(0, 10)
for i, s in enumerate(steps):
    x = i * 14.3; ax.add_patch(FancyBboxPatch((x + 0.4, 1), 12, 8, boxstyle='round,pad=0.3', fc='#f3f3f3' if i not in (3, 6) else '#fde9d4', ec='#333', lw=0.7))
    ax.text(x + 6.4, 5, s, ha='center', va='center', fontsize=5.6)
    if i < 6: ax.add_patch(FancyArrowPatch((x + 12.6, 5), (x + 14.5, 5), arrowstyle='-|>', mutation_scale=7, lw=0.7))
fig.savefig(f'{O}/gbr2_2_algoritma.png', bbox_inches='tight'); plt.close(fig)

# ---------- Gambar 3.1 contoh sinyal + foot ----------
BB, BA = signal.butter(2, [0.5, 10], btype='band', fs=500)
def feet(x):
    y = signal.filtfilt(BB, BA, x.astype(float)); y = (y - y.mean()) / y.std()
    pk, _ = signal.find_peaks(y, distance=165, prominence=0.8); d = np.gradient(y) * 500; ft = []
    for i in range(1, len(pk)):
        a, b = pk[i - 1], pk[i]; tr = a + np.argmin(y[a:b]); ms = tr + np.argmax(d[tr:b])
        if d[ms] > 0: ft.append((ms / 500 - (y[ms] - y[tr]) / d[ms], y[tr], ms, tr))
    return y, ft
e = np.load(f'{D}/contoh.npz'); c1, c2 = e['c1'], e['c2']; t = np.arange(len(c1)) / 500
fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.4, 3.9), dpi=200, gridspec_kw=dict(height_ratios=[1, 1.3]))
v1, v2 = c1 / 4095 * 3.1, c2 / 4095 * 3.1
m = (t >= 5) & (t < 9)
a1.plot(t[m], v1[m], color=C1, lw=0.8, label='CH1 (jari tangan)'); a1.plot(t[m], v2[m], color=C2, lw=0.8, label='CH2 (jari kaki)')
a1.set_ylabel('Tegangan ADC (V)'); a1.legend(frameon=False, fontsize=7, ncol=2, loc='upper right'); a1.set_title('(a) keluaran ADC ESP32 (simulasi)', fontsize=8, loc='left')
y1, f1 = feet(c1); y2, f2 = feet(c2)
m2 = (t >= 6.3) & (t < 7.9)
a2.plot(t[m2], y1[m2], color=C1, lw=1.1); a2.plot(t[m2], y2[m2], color=C2, lw=1.1)
for (tf_, yb, ms, tr), col, y in [(x, C1, y1) for x in f1] + [(x, C2, y2) for x in f2]:
    if 6.3 < tf_ < 7.9:
        a2.plot([tf_, ms / 500], [yb, y[ms]], color=col, lw=0.6, ls='--'); a2.axhline(yb, xmin=0, xmax=0, color=col)
        a2.plot([tf_ - 0.06, tf_ + 0.02], [yb, yb], color=col, lw=0.6, ls='--'); a2.plot(tf_, yb, 'o', ms=4, mfc='white', mec=col)
ft1 = [x[0] for x in f1 if 6.3 < x[0] < 7.7]; ft2 = [x[0] for x in f2 if ft1 and ft1[0] < x[0] < ft1[0] + 0.4]
if ft1 and ft2:
    yy = -2.4; a2.annotate('', xy=(ft2[0], yy), xytext=(ft1[0], yy), arrowprops=dict(arrowstyle='<->', lw=0.8))
    a2.text((ft1[0] + ft2[0]) / 2, yy - 0.45, f'Δt ≈ {(ft2[0]-ft1[0])*1e3:.0f} ms', ha='center', fontsize=7.5)
a2.set_ylim(-3.2, 3); a2.set_xlabel('Waktu (s)'); a2.set_ylabel('Ternormalisasi'); a2.set_title('(b) setelah filter digital, ○ = foot (perpotongan tangen)', fontsize=8, loc='left')
fig.tight_layout(); fig.savefig(f'{O}/gbr3_1_sinyal_simulasi.png', bbox_inches='tight'); plt.close(fig)

# ---------- Gambar 3.2 linearitas K4 ----------
k4 = R['K4']; x = np.array([r['ref'] for r in k4['rows']]); y = np.array([r['mean'] for r in k4['rows']]); s = np.array([r['sd'] for r in k4['rows']])
fig, ax = plt.subplots(figsize=(3.4, 2.5), dpi=200)
ax.plot([0, 220], [0, 220], color=G, lw=0.8, ls='--', label='ideal')
ax.errorbar(x, y, yerr=s, fmt='o', ms=4, color='k', capsize=2, label=f'terukur (y = {k4["slope"]:.3f}x {"+" if k4["intercept"]>=0 else "−"} {abs(k4["intercept"]):.2f}, R² = {k4["r2"]:.4f})')
ax.set_xlim(0, 220); ax.set_ylim(0, 220); ax.set_xlabel('Δt acuan (ms)'); ax.set_ylabel('Δt terukur (ms)'); ax.legend(frameon=False, fontsize=6, loc='upper left')
fig.tight_layout(); fig.savefig(f'{O}/gbr3_2_linearitas_k4.png', bbox_inches='tight'); plt.close(fig)
print('ok')
