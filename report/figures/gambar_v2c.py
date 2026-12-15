"""Blok diagram dan diagram alir untuk sistem akhir (v2c, pengolahan di ESP32). Jalankan dari root repo."""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
plt.rcParams.update({'font.family': 'DejaVu Serif'})
O = 'report/figures'; C1, C2 = '#d46a00', '#6a3d9a'
fig, ax = plt.subplots(figsize=(7.2, 3.0), dpi=200); ax.axis('off'); ax.set_xlim(-1, 100); ax.set_ylim(-6, 36)
def box(x, y, w, h, t, fc='#f3f3f3'):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.4', fc=fc, ec='#333', lw=0.8))
    ax.text(x + w / 2, y + h / 2, t, ha='center', va='center', fontsize=6.0)
def arr(p, q): ax.add_patch(FancyArrowPatch(p, q, arrowstyle='-|>', mutation_scale=8, lw=0.8, color='#333'))
for i, (y, nm, site, col) in enumerate([(24, 'CH1', 'jari telunjuk', C1), (6, 'CH2', 'ibu jari kaki', C2)]):
    box(0, y, 11, 8, f'LED IR +\nphotodiode\n({site})', fc='#fff')
    box(15, y, 12, 8, 'TIA\n100 kΩ ∥ 100 nF\nacuan VREF')
    box(31, y, 15, 8, 'Band-pass aktif\n0,37–10,5 Hz, ×98')
    box(50, y, 12, 8, 'Level shift\n1,65 V +\nproteksi')
    for a, c in [(11, 15), (27, 31), (46, 50)]: arr((a + 0.5, y + 4), (c - 0.5, y + 4))
    arr((62.5, y + 4), (65.5, 18 if i == 0 else 14))
    ax.text(0, y + 9.4, nm, color=col, fontsize=8, fontweight='bold')
box(66, 10, 14, 12, 'ESP32\nADC 12 bit\n500 Hz/kanal\nfilter → foot\n→ Δt, PWV, HR')
box(84, 10, 15, 12, 'Laptop\nSerial Monitor:\nangka Δt, PWV, HR\nSerial Plotter:\ngelombang')
arr((80.5, 16), (83.5, 16)); ax.text(82, 23.2, 'USB\n(data + daya 5 V)', ha='center', fontsize=5.5)
box(84, 27, 15, 5, 'Perintah L60, k, b0,\np, m (keyboard)', fc='#fff'); arr((91.5, 26.5), (91.5, 22.5))
box(4, -5, 66, 4.2, 'Catu dari USB: +5 V (VIN), −2 V (charge pump PWM GPIO25), VREF 1,65 V', fc='#fff')
fig.savefig(f'{O}/gbr1_1_blok_diagram_v2c.png', bbox_inches='tight'); plt.close(fig)

steps = ['ADC CH1, CH2\n500 Hz\n(timer micros)', 'Biquad HPF\n0,5 Hz + LPF\n10 Hz (sama\ndi 2 kanal)', 'Turunan,\nambang\n0,5·maks,\nrefrakter 0,33 s', 'Foot:\nperpotongan\ntangen', 'Pasangkan\nfoot CH1→CH2\n−50…400 ms', 'Median 15 Δt,\nbuang >3·MAD,\n− bias K3', 'PWV = ΔL/Δt\nHR = 60/\nmedian RR']
# dua baris (ular): langkah 1-4 kiri ke kanan, 5-7 kanan ke kiri, agar teks cukup besar
fig, ax = plt.subplots(figsize=(5.0, 2.4), dpi=300); ax.axis('off'); ax.set_xlim(0, 100); ax.set_ylim(0, 44)
W, H, X = 21, 16, [1.5, 26.5, 51.5, 76.5]
pos = [(X[0], 25), (X[1], 25), (X[2], 25), (X[3], 25), (X[3], 2), (X[2], 2), (X[1], 2)]
for i, (s_, (x, y)) in enumerate(zip(steps, pos)):
    ax.add_patch(FancyBboxPatch((x, y), W, H, boxstyle='round,pad=0.5', fc='#fde9d4' if i in (3, 6) else '#f3f3f3', ec='#333', lw=0.8))
    ax.text(x + W / 2, y + H / 2, s_.replace('\n(sama\ndi 2 kanal)', '\n(sama di 2 kanal)'), ha='center', va='center', fontsize=6.4)
    ax.text(x - 0.2, y + H + 1.3, f'{i + 1}', fontsize=7.6, fontweight='bold', color='#555')
for a, b in zip(pos[:-1], pos[1:]):
    if a[1] == b[1] and b[0] > a[0]: p0, p1 = (a[0] + W + 0.6, a[1] + H / 2), (b[0] - 0.6, b[1] + H / 2)
    elif a[1] == b[1]: p0, p1 = (a[0] - 0.6, a[1] + H / 2), (b[0] + W + 0.6, b[1] + H / 2)
    else: p0, p1 = (a[0] + W / 2, a[1] - 0.6), (b[0] + W / 2, b[1] + H + 0.6)
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle='-|>', mutation_scale=9, lw=0.9, color='#333'))
fig.savefig(f'{O}/gbr2_2_algoritma_esp32.png', bbox_inches='tight'); plt.close(fig)
