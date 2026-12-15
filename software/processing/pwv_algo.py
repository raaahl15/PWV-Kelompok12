"""Algoritma PWV 2 titik (dipakai GUI, analisis offline, dan simulasi).

Langkah: band-pass 0,5-10 Hz zero-phase -> deteksi puncak -> kaki gelombang
(perpotongan tangen, Chiu et al. 1991) -> pasangkan kaki CH1-CH2 ->
buang outlier (median +- 3 MAD) -> dt = median - bias -> PWV = dL/dt.
"""
import numpy as np
from scipy import signal

FS = 500.0
_B, _A = signal.butter(2, [0.5, 10], btype='bandpass', fs=FS)


def filter_ppg(x):
    x = np.asarray(x, float)
    if len(x) < 3 * max(len(_A), len(_B)) * 3:
        return x - x.mean()
    y = signal.filtfilt(_B, _A, x - x.mean())
    return y


def feet(x, fs=FS):
    """Kembalikan (waktu kaki [s], sinyal terfilter ternormalisasi, indeks puncak)."""
    y = filter_ppg(x)
    y = (y - y.mean()) / (y.std() + 1e-12)
    pk, _ = signal.find_peaks(y, distance=int(0.33 * fs), prominence=0.8)
    d = np.gradient(y) * fs
    ft = []
    for i in range(1, len(pk)):
        a, b = pk[i - 1], pk[i]
        tr = a + int(np.argmin(y[a:b]))                     # lembah sebelum puncak
        if b <= tr + 1:
            continue
        ms = tr + int(np.argmax(d[tr:b]))                   # kemiringan maksimum
        if d[ms] <= 0:
            continue
        ft.append(ms / fs - (y[ms] - y[tr]) / d[ms])        # perpotongan tangen
    return np.array(ft), y, pk


def pair_dt(f1, f2, lo=-0.05, hi=0.40):
    """Pasangkan tiap kaki CH1 dengan kaki CH2 pertama dalam jendela [lo, hi] s."""
    dts, t = [], []
    for a in f1:
        c = f2[(f2 > a + lo) & (f2 < a + hi)]
        if len(c):
            dts.append(c[0] - a); t.append(a)
    return np.array(dts), np.array(t)


def measure(c1, c2, dL_m=None, bias_s=0.0, fs=FS):
    """Hitung dt, PWV, HR dari dua rekaman. Hasil dict (None bila gagal)."""
    out = dict(dt_ms=None, dt_sd_ms=None, pwv=None, hr=None, n_beat=0, n_rej=0,
               feet1=np.array([]), feet2=np.array([]), y1=None, y2=None)
    if len(c1) < 3 * fs:
        return out
    f1, y1, pk1 = feet(c1, fs); f2, y2, _ = feet(c2, fs)
    out.update(feet1=f1, feet2=f2, y1=y1, y2=y2)
    if len(pk1) >= 3:
        out['hr'] = 60.0 / np.median(np.diff(pk1) / fs)
    dts, _ = pair_dt(f1, f2)
    if len(dts) < 3:
        return out
    med = np.median(dts)
    mad = 1.4826 * np.median(np.abs(dts - med)) + 1e-4
    ok = dts[np.abs(dts - med) < 3 * mad]
    dt = np.median(ok) - bias_s
    out.update(dt_ms=dt * 1e3, dt_sd_ms=np.std(ok) * 1e3, n_beat=len(ok), n_rej=len(dts) - len(ok))
    if dL_m and dt > 0.005:
        out['pwv'] = dL_m / dt
    return out


def adc_to_volt(x, a=3.1 / 4095, b=0.0):
    """Konversi ADC -> volt. Ganti a, b dengan hasil kalibrasi K1."""
    return a * np.asarray(x, float) + b
