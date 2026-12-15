"""Simulasi end-to-end PWV 2 titik (WO-012) - Kelompok 2 IM UGM.
Model: sinyal PPG sintetis -> rangkaian analog v1.1 (TIA + band-pass non-inverting + level shift)
-> ADC ESP32 12 bit 500 Hz -> filter digital zero-phase -> foot (intersecting tangent) -> dt -> PWV.
Semua hasil di sini adalah DATA SIMULASI, bukan pengukuran.
Jalankan: python3 simulasi_pwv.py <folder_output>
"""
import sys, json, os
import numpy as np
from scipy import signal

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
os.makedirs(OUT, exist_ok=True)
RNG = np.random.default_rng(12)
FS_A = 5000.0    # laju simulasi "analog"
FS = 500.0       # sampling ADC per kanal
VREF = 3.1       # rentang ADC atenuasi 11 dB

# ---------------- rangkaian analog v1.1 ----------------
NOM = dict(Rf1=100e3, Cf1=100e-9, Cin=10e-6, Rb=100e3, Rf2=100e3, Cf2=100e-9, Rg=1e3, Cc=10e-6, Rbias=50e3)
TOL = dict(Rf1=.05, Cf1=.10, Cin=.20, Rb=.05, Rf2=.05, Cf2=.10, Rg=.05, Cc=.20, Rbias=.05)

def draw(rng):
    return {k: v * (1 + rng.uniform(-TOL[k], TOL[k])) for k, v in NOM.items()}

def tf(p):
    """Fungsi alih tegangan TIA-out -> ADC (tanpa gain transimpedansi), plus kutub TIA."""
    # kutub TIA: 1/(1+s Rf1 Cf1)
    n, d = [1.0], [p['Rf1'] * p['Cf1'], 1.0]
    # HPF pasif Cin-Rb: sRC/(1+sRC)
    t = p['Cin'] * p['Rb']; n = np.polymul(n, [t, 0]); d = np.polymul(d, [t, 1])
    # non-inverting: 1 + Zf/Rg, Zf = Rf2/(1+s Rf2 Cf2) -> (Rg(1+sRfCf)+Rf)/(Rg(1+sRfCf))
    tau = p['Rf2'] * p['Cf2']
    n = np.polymul(n, [p['Rg'] * tau, p['Rg'] + p['Rf2']]); d = np.polymul(d, [p['Rg'] * tau, p['Rg']])
    # HPF kopling Cc-Rbias
    t = p['Cc'] * p['Rbias']; n = np.polymul(n, [t, 0]); d = np.polymul(d, [t, 1])
    return n, d

def bode(p, f):
    w = 2 * np.pi * f
    _, h = signal.freqs(*tf(p), worN=w)
    return h

def group_delay_at(p, f0):
    f = np.array([f0 * 0.999, f0 * 1.001]); h = bode(p, f)
    ph = np.unwrap(np.angle(h)); return -(ph[1] - ph[0]) / (2 * np.pi * (f[1] - f[0]))

def through_circuit(v_tia, p):
    b, a = signal.bilinear(*tf(p), fs=FS_A)
    zi = signal.lfilter_zi(b, a) * 0.0
    y, _ = signal.lfilter(b, a, v_tia - v_tia[0], zi=zi)
    return 1.65 + y

# ---------------- sinyal PPG sintetis ----------------
def pulse(phi, damp=1.0):
    return (np.exp(-((phi - 0.22) / (0.075 * damp)) ** 2) + 0.42 * np.exp(-((phi - 0.48) / (0.11 * damp)) ** 2))

def ppg_pair(T, hr, dt, rng, snr_db=30, resp=0.3, mains=0.05, motion=0, dc=(0.7, 0.5), mod=(0.02, 0.012), dt_jit=0.003, same_shape=False):
    t = np.arange(0, T, 1 / FS_A)
    rr = 60 / hr * (1 + 0.03 * rng.standard_normal(int(T * hr / 60) + 5))
    beats = np.cumsum(np.r_[0.3, rr])
    phase1 = np.zeros_like(t); phase2 = np.zeros_like(t) - 1
    s1 = np.zeros_like(t); s2 = np.zeros_like(t)
    dts = []
    for k in range(len(beats) - 1):
        L = beats[k + 1] - beats[k]
        d = dt + dt_jit * rng.standard_normal(); dts.append(d)
        for s, off in ((s1, 0.0), (s2, d)):
            m = (t >= beats[k] + off) & (t < beats[k] + off + 1.6 * L)
            s[m] += pulse((t[m] - beats[k] - off) / L)
    if not same_shape:
        # jari kaki: gelombang lebih landai (efek low-pass arteri perifer), tau 12 ms
        a = np.exp(-1 / (FS_A * 0.012)); s2 = signal.lfilter([1 - a], [1, -a], s2)
    out = []
    for i, s in enumerate((s1, s2)):
        resp_w = resp * np.sin(2 * np.pi * 0.25 * t + rng.uniform(0, 6))
        x = dc[i] * (1 + mod[i] * (s + resp_w * 0.5))
        x += dc[i] * mod[i] * mains * np.sin(2 * np.pi * 50 * t)
        p_sig = np.var(dc[i] * mod[i] * s)
        x += np.sqrt(p_sig / 10 ** (snr_db / 10)) * rng.standard_normal(len(t))
        if motion:
            for c in rng.uniform(2, T - 2, motion):
                m = np.abs(t - c) < 0.4
                x[m] += dc[i] * mod[i] * 3 * np.sin(2 * np.pi * 2 * (t[m] - c))
        out.append(x)
    return t, out[0], out[1], np.array(dts)

def adc(v):
    v = v[:: int(FS_A / FS)]
    code = np.clip(np.round(v / VREF * 4095), 0, 4095)
    return code

# ---------------- algoritma ----------------
BB, BA = signal.butter(2, [0.5, 10], btype='band', fs=FS)

def feet(x):
    y = signal.filtfilt(BB, BA, x.astype(float))
    y = (y - y.mean()) / (y.std() + 1e-12)
    pk, _ = signal.find_peaks(y, distance=int(0.33 * FS), prominence=0.8)
    d = np.gradient(y) * FS
    ft = []
    for i in range(1, len(pk)):
        a = pk[i - 1]; b = pk[i]
        tr = a + np.argmin(y[a:b])                         # lembah sebelum puncak
        ms = tr + np.argmax(d[tr:b]) if b > tr else b      # titik kemiringan maks
        if d[ms] <= 0: continue
        t_ms = ms / FS
        ft.append(t_ms - (y[ms] - y[tr]) / d[ms])          # perpotongan tangen dg garis lembah
    return np.array(ft), y, pk

def measure_dt(c1, c2, bias=0.0):
    f1, *_ = feet(c1); f2, *_ = feet(c2)
    dts = []
    for a in f1:
        c = f2[(f2 > a - 0.05) & (f2 < a + 0.4)]
        if len(c): dts.append(c[0] - a)
    dts = np.array(dts)
    med = np.median(dts); mad = np.median(np.abs(dts - med)) * 1.4826 + 1e-6
    ok = dts[np.abs(dts - med) < 3 * mad]
    return np.median(ok) - bias, ok, len(dts) - len(ok)

def hr_of(c):
    _, _, pk = feet(c)
    return 60 / np.median(np.diff(pk) / FS)

DEV = (draw(RNG), draw(RNG))   # satu "alat" dengan toleransi komponen acak

def run(dt, T=30, hr=72, rng=RNG, p1=None, p2=None, bias=0.0, **kw):
    p1 = p1 or DEV[0]; p2 = p2 or DEV[1]
    t, v1, v2, true_dts = ppg_pair(T, hr, dt, rng, **kw)
    c1 = adc(through_circuit(v1, p1)); c2 = adc(through_circuit(v2, p2))
    n = int(5 * FS); c1, c2 = c1[n:], c2[n:]   # buang 5 s settling
    est, ok, rej = measure_dt(c1, c2, bias)
    return dict(dt_est=est, dt_true=np.median(true_dts), n=len(ok), rej=rej, hr=hr_of(c1), c1=c1, c2=c2)

res = {}
# ---- (A) Bode + Monte Carlo ketidakcocokan kanal ----
f = np.logspace(-2, 2.5, 400)
hn = bode(NOM, f)
mc = [(group_delay_at(draw(RNG), 1.2) - group_delay_at(draw(RNG), 1.2)) for _ in range(2000)]
gd_nom = group_delay_at(NOM, 1.2)
mag_db = 20 * np.log10(np.abs(hn))
pk_db = mag_db.max(); band = f[mag_db >= pk_db - 3]
res['bode'] = dict(gain_mid_db=round(float(pk_db), 1), gain_mid=round(float(10 ** (pk_db / 20)), 1),
                   f_low=round(float(band.min()), 2), f_high=round(float(band.max()), 1),
                   gd_1p2_ms=round(gd_nom * 1e3, 1),
                   mismatch_sd_ms=round(float(np.std(mc)) * 1e3, 2), mismatch_p95_ms=round(float(np.percentile(np.abs(mc), 95)) * 1e3, 2))
np.savez(os.path.join(OUT, 'bode.npz'), f=f, h=hn, mc=np.array(mc))

# ---- (B) K3: sinyal sama ke 2 kanal (dt=0), 20 pasang komponen acak ----
k3 = []
for i in range(20):
    pa, pb = draw(RNG), draw(RNG)
    r = run(0.0, T=30, p1=pa, p2=pb, same_shape=True, dc=(1.0, 1.0), mod=(0.02, 0.02))
    k3.append(r['dt_est'])
k3 = np.array(k3)
k3d = np.array([run(0.0, T=30, same_shape=True, dc=(1.0, 1.0), mod=(0.02, 0.02))['dt_est'] for _ in range(10)])
BIAS = float(np.mean(k3d))
res['K3'] = dict(dev_mean_ms=round(BIAS * 1e3, 2), dev_sd_ms=round(float(np.std(k3d, ddof=1)) * 1e3, 2), dev_n=10,
                 mc_mean_ms=round(float(np.mean(k3)) * 1e3, 2), mc_sd_ms=round(float(np.std(k3, ddof=1)) * 1e3, 2), mc_n=20)

# ---- (C) K4: dt terprogram ----
k4 = []
for dt in [0.05, 0.10, 0.15, 0.20]:
    vals = [run(dt, T=30, bias=BIAS, same_shape=True, dc=(1.0, 1.0), mod=(0.02, 0.02))['dt_est'] for _ in range(5)]
    vals = np.array(vals) * 1e3
    k4.append(dict(ref=dt * 1e3, mean=round(float(vals.mean()), 2), sd=round(float(vals.std(ddof=1)), 2),
                   err=round(float((vals.mean() - dt * 1e3) / (dt * 1e3) * 100), 2)))
x = np.array([r['ref'] for r in k4]); y = np.array([r['mean'] for r in k4])
sl, ic = np.polyfit(x, y, 1); r2 = 1 - np.sum((y - (sl * x + ic)) ** 2) / np.sum((y - y.mean()) ** 2)
res['K4'] = dict(rows=k4, slope=round(float(sl), 4), intercept=round(float(ic), 2), r2=round(float(r2), 5))

# ---- (D) K6: 3 subjek virtual x 5 pengukuran ----
subj = [('S1', 0.60, 8.0, 68), ('S2', 0.65, 9.5, 75), ('S3', 0.58, 7.0, 62)]
k6 = []
ex = None
for name, dl, pwv, hr in subj:
    dts, pw, hrs = [], [], []
    for j in range(5):
        dl_m = dl + 0.005 * RNG.standard_normal()   # ketidakpastian pita ukur +-0,5 cm
        r = run(dl / pwv, T=30, hr=hr, bias=BIAS)
        if name == 'S1' and j == 0: np.savez(os.path.join(OUT, 'contoh.npz'), c1=r['c1'], c2=r['c2'], dt=r['dt_est'])
        dts.append(r['dt_est'] * 1e3); pw.append(dl_m / r['dt_est']); hrs.append(r['hr'])
        if ex is None: ex = r
    dts, pw = np.array(dts), np.array(pw)
    k6.append(dict(subj=name, dL_cm=dl * 100, pwv_true=pwv, dt_mean=round(float(dts.mean()), 1), dt_sd=round(float(dts.std(ddof=1)), 1),
                   pwv_mean=round(float(pw.mean()), 2), pwv_sd=round(float(pw.std(ddof=1)), 2),
                   cv=round(float(pw.std(ddof=1) / pw.mean() * 100), 1), err=round(float((pw.mean() - pwv) / pwv * 100), 1),
                   hr=round(float(np.mean(hrs)), 0)))
res['K6'] = k6

# ---- (E) K7: ketahanan ----
dl, pwv = 0.60, 8.0
def k7(label, **kw):
    v = [0.60 / run(dl / pwv, T=30, bias=BIAS, **kw)['dt_est'] for _ in range(5)]
    return dict(kondisi=label, pwv=round(float(np.mean(v)), 2), sd=round(float(np.std(v, ddof=1)), 2))
base = k7('Normal (SNR 30 dB)')
rows = [base, k7('Noise tinggi (SNR 15 dB)', snr_db=15), k7('Baseline napas 3x', resp=0.9),
        k7('Interferensi 50 Hz 10x', mains=0.5), k7('Artefak gerak (3 kejadian/30 s)', motion=3)]
for r in rows: r['delta'] = round((r['pwv'] - base['pwv']) / base['pwv'] * 100, 1)
res['K7'] = rows
res['fs'] = FS; res['bias_ms'] = round(BIAS * 1e3, 2)
json.dump(res, open(os.path.join(OUT, 'hasil_simulasi.json'), 'w'), indent=1)
print(json.dumps(res, indent=1))
