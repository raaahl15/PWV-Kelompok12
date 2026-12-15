"""Statistik + gambar Bab 3 dari data pengukuran 1 subjek.
Jalankan dari root repo: python3 software/processing/analisis_pengukuran.py"""
import json, csv
import numpy as np
from scipy import stats
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family': 'DejaVu Serif', 'font.size': 9, 'axes.spines.top': False, 'axes.spines.right': False})
SRC, O = 'data/processed/pengukuran_1subjek_2026-12-15.csv', 'report/figures'
DL = 60.0
rows = list(csv.DictReader(open(SRC)))
k3 = [r for r in rows if r['uji'] == 'K3']
R = [r for r in rows if r['kondisi'] == 'Istirahat']; S = [r for r in rows if r['kondisi'].startswith('Setelah')]
f = lambda L, k: np.array([float(r[k]) for r in L])
def desk(x): return dict(mean=float(x.mean()), sd=float(x.std(ddof=1)), cv=float(100 * x.std(ddof=1) / x.mean()), min=float(x.min()), max=float(x.max()))
out = {'k3': {'bias': desk(f(k3, 'dt_ms')), 'sd_dalam': desk(f(k3, 'sd_ms')), 'n': desk(f(k3, 'n_k3')),
              'terakhir': float(f(k3, 'dt_ms')[-1]), 'rows': k3}}
for nm, L in [('istirahat', R), ('squat', S)]:
    out[nm] = {k: desk(f(L, k)) for k in ['dt_ms', 'sd_ms', 'pwv_m_s', 'hr_bpm']}
    out[nm]['pwv_dari_dt'] = desk(10 * DL / f(L, 'dt_ms'))
    out[nm]['dL_efektif'] = desk(f(L, 'pwv_m_s') * f(L, 'dt_ms') / 10)
    out[nm]['rows'] = L
for k in ['dt_ms', 'pwv_m_s', 'hr_bpm']:
    a, b = f(R, k), f(S, k); t = stats.ttest_ind(b, a, equal_var=False)
    out['beda_' + k] = dict(delta=float(b.mean() - a.mean()), persen=float(100 * (b.mean() / a.mean() - 1)), t=float(t.statistic), p=float(t.pvalue))
allL = R + S; hr, pwv = f(allL, 'hr_bpm'), f(allL, 'pwv_m_s')
lr = stats.linregress(hr, pwv); out['pwv_vs_hr'] = dict(slope=float(lr.slope), intercept=float(lr.intercept), r=float(lr.rvalue), p=float(lr.pvalue))
lrs = stats.linregress(f(S, 'hr_bpm'), f(S, 'pwv_m_s')); out['pwv_vs_hr_squat'] = dict(slope=float(lrs.slope), r=float(lrs.rvalue), p=float(lrs.pvalue))
json.dump(out, open('data/processed/hasil_pengukuran.json', 'w'), indent=1, ensure_ascii=False)
C1, C2 = '#3a6ea5', '#c0392b'
# Gambar K3
fig, ax = plt.subplots(figsize=(4.6, 2.6), dpi=200)
x = np.arange(1, 6); ax.errorbar(x, f(k3, 'dt_ms'), yerr=f(k3, 'sd_ms'), fmt='o', color='#333', capsize=3, ms=4)
ax.axhline(0, color='#999', lw=0.6); ax.axhline(out['k3']['bias']['mean'], color=C1, ls='--', lw=0.8)
ax.text(5.35, out['k3']['bias']['mean'], f"rata-rata\n{out['k3']['bias']['mean']:.2f} ms".replace('.', ','), fontsize=7, color=C1, va='center')
ax.set_xticks(x); ax.set_xticklabels([f'K3-{i}' for i in x]); ax.set_xlim(0.5, 6.3)
ax.set_ylabel('Bias Δt (ms)'); ax.set_ylim(-2, 4)
fig.tight_layout(); fig.savefig(f'{O}/gbr3_1_k3_bias.png', bbox_inches='tight'); plt.close(fig)
# Gambar istirahat vs squat
fig, axs = plt.subplots(1, 3, figsize=(7.0, 2.6), dpi=200)
for ax, k, lab in zip(axs, ['dt_ms', 'pwv_m_s', 'hr_bpm'], ['Δt (ms)', 'PWV (m/s)', 'HR (bpm)']):
    for i, (L, c) in enumerate([(R, C1), (S, C2)]):
        v = f(L, k); j = np.linspace(-0.12, 0.12, len(v))
        ax.scatter(i + j, v, s=10, color=c, alpha=0.75, zorder=3)
        ax.errorbar(i + 0.3, v.mean(), yerr=v.std(ddof=1), fmt='s', color='k', ms=4, capsize=3, zorder=4)
    ax.set_xticks([0, 1]); ax.set_xticklabels(['Istirahat', 'Setelah\nsquat']); ax.set_xlim(-0.5, 1.6); ax.set_ylabel(lab)
fig.tight_layout(); fig.savefig(f'{O}/gbr3_2_istirahat_squat.png', bbox_inches='tight'); plt.close(fig)
# Gambar PWV vs HR
fig, ax = plt.subplots(figsize=(4.4, 3.0), dpi=200)
ax.scatter(f(R, 'hr_bpm'), f(R, 'pwv_m_s'), color=C1, s=14, label='Istirahat')
ax.scatter(f(S, 'hr_bpm'), f(S, 'pwv_m_s'), color=C2, s=14, label='Setelah squat')
xx = np.linspace(hr.min() - 2, hr.max() + 2, 10); ax.plot(xx, lr.intercept + lr.slope * xx, color='#555', lw=0.8, ls='--')
ax.text(0.03, 0.95, f'PWV = {lr.slope:.4f}·HR + {lr.intercept:.2f}\nr = {lr.rvalue:.3f}'.replace('.', ','), transform=ax.transAxes, fontsize=7, va='top')
ax.set_xlabel('HR (bpm)'); ax.set_ylabel('PWV (m/s)'); ax.legend(frameon=False, fontsize=7, loc='lower right')
fig.tight_layout(); fig.savefig(f'{O}/gbr3_3_pwv_hr.png', bbox_inches='tight'); plt.close(fig)
# Gambar urutan rekaman
fig, ax = plt.subplots(figsize=(6.4, 2.5), dpi=200)
lab = [r['kode'] for r in allL]; xi = np.arange(len(allL))
ax.plot(xi[:10], f(R, 'pwv_m_s'), 'o-', color=C1, ms=3, lw=0.8, label='PWV istirahat')
ax.plot(xi[10:], f(S, 'pwv_m_s'), 'o-', color=C2, ms=3, lw=0.8, label='PWV setelah squat')
ax.set_ylabel('PWV (m/s)'); ax.set_xticks(xi); ax.set_xticklabels(lab, fontsize=6.5)
a2 = ax.twinx(); a2.plot(xi, hr, 's:', color='#777', ms=2.5, lw=0.7, label='HR'); a2.set_ylabel('HR (bpm)'); a2.spines['top'].set_visible(False)
h1, l1 = ax.get_legend_handles_labels(); h2, l2 = a2.get_legend_handles_labels(); ax.legend(h1 + h2, l1 + l2, frameon=False, fontsize=7, loc='upper left')
fig.tight_layout(); fig.savefig(f'{O}/gbr3_4_urutan.png', bbox_inches='tight'); plt.close(fig)
print(json.dumps({k: v for k, v in out.items() if not isinstance(v, dict) or 'rows' not in v}, indent=1, ensure_ascii=False))
for nm in ['istirahat', 'squat']: print(nm, {k: out[nm][k] for k in ['pwv_m_s', 'hr_bpm', 'dt_ms', 'pwv_dari_dt', 'dL_efektif']})
print('k3', out['k3']['bias'], out['k3']['n'])
