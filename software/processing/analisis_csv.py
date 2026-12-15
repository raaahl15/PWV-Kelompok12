"""Analisis offline rekaman CSV dari GUI (untuk tabel laporan).

    python analisis_csv.py data_rekaman/UKUR_*.csv --dL 60 --bias 1.3
    python analisis_csv.py data_rekaman/K3_*.csv            (tanpa dL -> hanya dt/bias)

Mencetak per file: fs aktual (K2), sampel hilang, dt, PWV, HR; lalu rata-rata, SD, CV.
"""
import argparse, csv, glob
import numpy as np
import pwv_algo as algo

ap = argparse.ArgumentParser()
ap.add_argument('files', nargs='+')
ap.add_argument('--dL', type=float, help='ΔL dalam cm')
ap.add_argument('--bias', type=float, default=0.0, help='bias K3 dalam ms')
a = ap.parse_args()

files = sorted(sum((glob.glob(f) for f in a.files), []))
hasil = []
print(f'{"file":32s} {"fs(Hz)":>7s} {"hilang":>6s} {"dt(ms)":>8s} {"sd":>6s} {"PWV":>6s} {"HR":>5s}')
for fn in files:
    d = np.array([[float(v) for v in r] for r in list(csv.reader(open(fn)))[1:]])
    n, t, c1, c2 = d.T
    fs = (len(t) - 1) / (t[-1] - t[0])                 # fs dari jam PC (K2)
    hilang = int(n[-1] - n[0] + 1 - len(n))
    r = algo.measure(c1, c2, a.dL / 100 if a.dL else None, a.bias / 1e3)
    if r['dt_ms'] is None:
        print(f'{fn[-32:]:32s}  gagal deteksi'); continue
    hasil.append(r)
    pwv = f'{r["pwv"]:6.2f}' if r['pwv'] else '    --'
    print(f'{fn[-32:]:32s} {fs:7.1f} {hilang:6d} {r["dt_ms"]:8.2f} {r["dt_sd_ms"]:6.2f} {pwv} {r["hr"]:5.0f}')

if len(hasil) > 1:
    dt = np.array([r['dt_ms'] for r in hasil])
    print(f'\nΔt  : {dt.mean():.2f} ± {dt.std(ddof=1):.2f} ms (n={len(dt)})')
    if a.dL:
        p = np.array([r['pwv'] for r in hasil])
        print(f'PWV : {p.mean():.2f} ± {p.std(ddof=1):.2f} m/s, CV = {100 * p.std(ddof=1) / p.mean():.1f} %')
