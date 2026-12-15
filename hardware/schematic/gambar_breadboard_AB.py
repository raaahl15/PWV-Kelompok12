"""Ilustrasi breadboard langkah A (rel daya) dan B (VREF) - rangkaian v2 USB."""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
import sys

fig, ax = plt.subplots(figsize=(13, 7.2)); ax.set_xlim(-9, 31); ax.set_ylim(-7.5, 17.5); ax.axis('off'); ax.set_aspect('equal')
P = 0.62  # jarak lubang
def X(c): return c * P
# ---------- breadboard
ax.add_patch(FancyBboxPatch((X(0.2), -0.2), X(30.6), 15.2, boxstyle='round,pad=0.2', fc='#f4f1ea', ec='#999'))
rows_top_rail = {'+': 14.2, '-': 13.6}; rows_bot_rail = {'+': 0.4, '-': 1.0}
y_rows = {r: 3.0 + i * 0.62 for i, r in enumerate('abcde')}; y_rows.update({r: 7.6 + i * 0.62 for i, r in enumerate('fghij')})
for c in range(1, 31):
    for r, y in y_rows.items(): ax.add_patch(Rectangle((X(c) - .1, y - .1), .2, .2, fc='#555', ec='none'))
    for y in list(rows_top_rail.values()) + list(rows_bot_rail.values()):
        if c % 6: ax.add_patch(Rectangle((X(c) - .1, y - .1), .2, .2, fc='#555', ec='none'))
    if c % 5 == 0 or c == 1:
        ax.text(X(c), 2.3, str(c), ha='center', fontsize=7, color='#666'); ax.text(X(c), 11.0, str(c), ha='center', fontsize=7, color='#666')
for r, y in y_rows.items(): ax.text(X(0.6), y, r, ha='center', va='center', fontsize=7, color='#666')
ax.add_patch(Rectangle((X(0.6), 5.9), X(29.8), 0.9, fc='#e3ded2', ec='none')); ax.text(X(15.5), 6.35, 'parit tengah', ha='center', va='center', fontsize=8, color='#888')
# garis rel
for y, col, lab in [(14.55, '#c0392b', 'rel MERAH atas = 5 V  (dari VIN)'), (13.25, '#1f4e99', 'rel BIRU atas = GND'),
                    (0.05, '#c0392b', 'rel MERAH bawah = 3V3'), (1.35, '#1f4e99', 'rel BIRU bawah = GND')]:
    ax.plot([X(1), X(30)], [y, y], color=col, lw=2)
    ax.text(X(30.8), y, lab, va='center', fontsize=9, color=col, weight='bold')
# ---------- ESP32 (di luar breadboard)
ax.add_patch(FancyBboxPatch((-8.3, 4.0), 5.6, 8.2, boxstyle='round,pad=0.2', fc='#1d2733', ec='k'))
ax.text(-5.5, 11.4, 'ESP32', color='w', ha='center', fontsize=12, weight='bold'); ax.text(-5.5, 10.7, '(port USB di bawah)', color='#bbb', ha='center', fontsize=7)
pins = {'VIN': (-3.0, 9.5), 'GND': (-3.0, 8.5), '3V3': (-3.0, 6.0), 'GND ': (-3.0, 5.0)}
for k, (x, y) in pins.items():
    ax.plot(x, y, 'o', color='gold', ms=7); ax.text(x - 0.35, y, k.strip(), color='w', ha='right', va='center', fontsize=9, weight='bold')
ax.add_patch(Rectangle((-6.3, 3.4), 1.6, 0.8, fc='#999', ec='k')); ax.text(-5.5, 2.9, 'USB → laptop', ha='center', fontsize=8)
def wire(pts, col, lw=2.6):
    xs, ys = zip(*pts); ax.plot(xs, ys, color=col, lw=lw, solid_capstyle='round', zorder=5)
    ax.plot(*pts[-1], 'o', color=col, ms=6, zorder=6)
# A1-A3
wire([pins['VIN'], (-1.5, 9.5), (-1.5, 14.2), (X(2), 14.2)], '#e74c3c'); 
wire([pins['GND'], (-1.0, 8.5), (-1.0, 13.6), (X(3), 13.6)], '#222'); 
wire([pins['3V3'], (-1.5, 6.0), (-1.5, 0.4), (X(2), 0.4)], '#e67e22'); 
wire([pins['GND '], (-1.0, 5.0), (-1.0, 1.0), (X(3), 1.0)], '#222')
# A3: jumper GND atas-bawah di kolom 29
wire([(X(29.4), 13.6), (X(29.4), 1.0)], '#222', 2); 
# A4: kapasitor di rel atas (kolom 5)
ax.plot([X(5), X(5)], [14.2, 13.6], color='#d4ac0d', lw=5, zorder=4); 
ax.add_patch(Rectangle((X(7.3), 13.45), 0.7, 0.9, fc='#2c3e50', ec='k', zorder=4)); 
ax.text(X(7.9), 14.35, '+', fontsize=9, color='w', zorder=5, weight='bold')
# ---------- B: VREF kolom 10 (a-e)
c = 10
ax.add_patch(Rectangle((X(c) - .25, y_rows['a'] - .3), .5, y_rows['e'] - y_rows['a'] + .6, fc='none', ec='#8e44ad', lw=2, ls='--'))
ax.text(X(c), y_rows['e'] + 0.55, 'VREF\n(kolom 10, a–e)', ha='center', fontsize=9, color='#8e44ad', weight='bold')
def res(p1, p2, lab, col='#d2b48c'):
    ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color='#777', lw=1.5, zorder=4)
    mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
    ax.add_patch(FancyBboxPatch((mx - .35, my - .14), .7, .28, boxstyle='round,pad=0.05', fc=col, ec='k', zorder=5))

res((X(c), y_rows['a']), (X(c - 3), 0.4), 'B2: 1 kΩ\n3V3→VREF')
res((X(c), y_rows['b']), (X(c + 3), 1.0), 'B2: 1 kΩ\nVREF→GND')
ax.plot([X(c), X(c + 7)], [y_rows['c'], 1.0], color='#777', lw=1.5, zorder=4)
ax.add_patch(Rectangle((X(c + 4.6) - .3, 2.05), .6, .8, fc='#2c3e50', ec='k', zorder=5)); ax.text(X(c + 4.6), 2.45, '+', color='w', ha='center', va='center', fontsize=8, zorder=6, weight='bold')

ax.plot([X(c), X(c + 11)], [y_rows['d'], 1.0], color='#d4ac0d', lw=2, zorder=4); 
def tag(x, y, t, col='#c0392b'):
    ax.add_patch(plt.Circle((x, y), 0.42, fc=col, ec='w', zorder=8)); ax.text(x, y, t, color='w', ha='center', va='center', fontsize=8, weight='bold', zorder=9)
tag(-1.5, 12.0, '1'); tag(-1.5, 3.0, '2', '#e67e22'); tag(-1.0, 11.0, '3', '#222'); tag(X(29.4), 7.3, '4', '#222')
tag(X(5), 15.3, '5', '#d4ac0d'); tag(X(7.8), 15.3, '6', '#2c3e50')
tag(X(7.2), 2.3, '7', '#8e44ad'); tag(X(13.6), 2.0, '8', '#8e44ad'); tag(X(15.4), 3.4, '9', '#8e44ad'); tag(X(19.5), 2.4, '10', '#8e44ad')
leg = ['1  Kabel merah: VIN ESP32 → rel merah ATAS (5 V)', '2  Kabel oranye: 3V3 ESP32 → rel merah BAWAH (3V3)',
       '3  Kabel hitam: GND ESP32 → kedua rel biru', '4  Kabel hitam: rel biru atas ↔ rel biru bawah',
       '5  Kapasitor 100 nF: rel 5 V ↔ GND atas', '6  Elektrolit 10 µF: kaki + di 5 V, − di GND atas',
       '7  Resistor 1 kΩ: rel 3V3 → lubang a10', '8  Resistor 1 kΩ: lubang b10 → rel GND bawah',
       '9  Elektrolit 10 µF: kaki + di c10, − di rel GND bawah', '10 Kapasitor 100 nF: lubang d10 → rel GND bawah']
for i, t in enumerate(leg):
    ax.text(-8.3 + (i % 2) * 19.5, -1.3 - (i // 2) * 1.15, t, fontsize=9.5, family='monospace')
ax.text(X(15.5), 16.6, 'Langkah A (rel daya) dan B (VREF 1,65 V) — rangkaian v2 USB', ha='center', fontsize=13, weight='bold')
fig.savefig(sys.argv[1], dpi=110, bbox_inches='tight')
