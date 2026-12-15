"""GUI PWV 2-Titik - Kelompok 2 Topik 12 (Instrumentasi Medis UGM 2026)

Pakai:
    pip install pyserial numpy scipy matplotlib
    python pwv_gui.py --port COM5          (Windows; Linux: /dev/ttyUSB0, Mac: /dev/cu.usbserial-xxx)
    python pwv_gui.py --demo               (tanpa alat, sinyal sintetis dt = 85 ms)

Tombol:
    [Kalibrasi K3]  rekam 30 s dengan sinyal SAMA di CH1 & CH2 -> simpan bias dt
    [Rekam 30 s]    rekam subjek 30 s -> tampil dt, PWV, HR -> simpan CSV mentah + hasil
    [Reset bias]    bias = 0
Isi dL (cm) di kotak teks lalu Enter.
"""
import argparse, csv, json, os, sys, threading, time
from collections import deque
from datetime import datetime

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Button, TextBox

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'processing'))
import pwv_algo as algo  # noqa: E402

FS = 500
TAMPIL_S = 5          # lebar grafik (s)
JENDELA_S = 30        # jendela analisis (s)
REKAM_S = 30
DIR_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data_rekaman')
F_BIAS = os.path.join(DIR_DATA, 'bias_k3.json')


# ------------------------------------------------------------------ sumber data
class Sumber:
    def __init__(self):
        n = FS * 60
        self.c1, self.c2, self.n, self.t = (deque(maxlen=n) for _ in range(4))
        self.lock = threading.Lock()
        self.hilang = 0
        self.total = 0
        self.t0 = None
        self.rekam = None            # list saat merekam
        self.jalan = True
        self.total_ambil = 0
        self.status = ''

    def tambah(self, n, a, b):
        with self.lock:
            if self.n and n != self.n[-1] + 1 and n > self.n[-1]:
                self.hilang += n - self.n[-1] - 1
            t = time.time()
            if self.t0 is None:
                self.t0 = t
            self.c1.append(a); self.c2.append(b); self.n.append(n); self.t.append(t)
            self.total += 1
            if self.rekam is not None:
                self.rekam.append((n, round(t - self.t0, 4), a, b))

    def ambil(self, detik):
        with self.lock:
            k = min(len(self.c1), int(detik * FS))
            self.total_ambil = self.total
            if k == 0:
                return np.array([]), np.array([])
            return np.array(list(self.c1)[-k:]), np.array(list(self.c2)[-k:])

    def fs_aktual(self):
        with self.lock:
            if len(self.t) < FS * 5:
                return None
            k = FS * 5
            return (k - 1) / (self.t[-1] - self.t[-k]) if self.t[-1] > self.t[-k] else None


class SumberSerial(Sumber):
    def __init__(self, port, baud):
        super().__init__()
        import serial
        self.ser = serial.Serial(port, baud, timeout=1)
        time.sleep(1.5)                      # ESP32 reset saat port dibuka
        self.ser.reset_input_buffer()
        self.ser.write(b'r')
        threading.Thread(target=self._baca, daemon=True).start()

    def _baca(self):
        sisa = b''
        while self.jalan:
            try:
                data = self.ser.read(self.ser.in_waiting or 1)
            except Exception as e:           # kabel dicabut dll.
                self.status = f'Serial error: {e}'
                time.sleep(0.5); continue
            sisa += data
            *baris, sisa = sisa.split(b'\n')
            for b in baris:
                if not b or b.startswith(b'#'):
                    continue
                try:
                    n, a, c = b.decode().strip().split(',')
                    self.tambah(int(n), int(a), int(c))
                except ValueError:
                    pass


class SumberDemo(Sumber):
    """Sinyal PPG sintetis: CH2 tertunda dt_demo dari CH1."""
    def __init__(self, dt_demo=0.085, hr=70, seed=1):
        super().__init__()
        self.dt, self.hr = dt_demo, hr
        self.rng = np.random.default_rng(seed)
        threading.Thread(target=self._gen, daemon=True).start()

    @staticmethod
    def _pulsa(ph):
        return np.exp(-((ph - 0.15) / 0.06) ** 2) + 0.4 * np.exp(-((ph - 0.42) / 0.09) ** 2)

    def _gen(self):
        n, t_next, T = 0, time.time(), 60 / self.hr
        while self.jalan:
            now = time.time()
            while t_next <= now:
                t = n / FS
                a = 2048 + 600 * self._pulsa((t % T) / T) + 60 * np.sin(2 * np.pi * 0.25 * t)
                b = 2048 + 450 * self._pulsa(((t - self.dt) % T) / T) + 40 * np.sin(2 * np.pi * 0.25 * t + 1)
                a += self.rng.normal(0, 8); b += self.rng.normal(0, 8)
                self.tambah(n, int(np.clip(a, 0, 4095)), int(np.clip(b, 0, 4095)))
                n += 1; t_next += 1 / FS
            time.sleep(0.01)


# ------------------------------------------------------------------ aplikasi
class App:
    def __init__(self, src, label_sumber):
        self.src = src
        self.dL_cm = None
        self.bias_s = self._muat_bias()
        self.mode = None                     # None | 'K3' | 'UKUR'
        self.t_mulai = 0
        self.hasil_akhir = ''
        os.makedirs(DIR_DATA, exist_ok=True)

        self.fig = plt.figure(figsize=(12, 7))
        self.fig.canvas.manager.set_window_title('PWV 2-Titik - Kelompok 2')
        self.ax1 = self.fig.add_axes([0.06, 0.58, 0.62, 0.34])
        self.ax2 = self.fig.add_axes([0.06, 0.17, 0.62, 0.34], sharex=self.ax1)
        tt = np.arange(TAMPIL_S * FS) / FS - TAMPIL_S
        self.l1, = self.ax1.plot(tt, np.zeros_like(tt), color='#c0392b', lw=1.2)
        self.l2, = self.ax2.plot(tt, np.zeros_like(tt), color='#2471a3', lw=1.2)
        self.m1, = self.ax1.plot([], [], 'kv', ms=7)
        self.m2, = self.ax2.plot([], [], 'kv', ms=7)
        self.ax1.set_title('CH1 - jari tangan (terfilter)', loc='left', fontsize=10)
        self.ax2.set_title('CH2 - jari kaki (terfilter)', loc='left', fontsize=10)
        self.ax2.set_xlabel('waktu (s)')
        for a in (self.ax1, self.ax2):
            a.set_xlim(-TAMPIL_S, 0); a.grid(alpha=.3); a.set_yticks([])
        self.fig.text(0.06, 0.96, f'PWV 2-Titik  |  sumber: {label_sumber}', fontsize=12, weight='bold')

        self.txt = self.fig.text(0.72, 0.92, '', va='top', family='monospace', fontsize=11)
        self.txt_status = self.fig.text(0.06, 0.03, '', fontsize=10, color='#7d6608')

        self.tb = TextBox(self.fig.add_axes([0.80, 0.36, 0.12, 0.05]), 'ΔL (cm) ', initial='')
        self.tb.on_submit(self._set_dL)
        self.b_k3 = Button(self.fig.add_axes([0.72, 0.27, 0.21, 0.06]), 'Kalibrasi K3 (30 s)')
        self.b_ukur = Button(self.fig.add_axes([0.72, 0.19, 0.21, 0.06]), 'Rekam 30 s', color='#d5f5e3')
        self.b_reset = Button(self.fig.add_axes([0.72, 0.11, 0.21, 0.06]), 'Reset bias')
        self.b_k3.on_clicked(lambda e: self._mulai('K3'))
        self.b_ukur.on_clicked(lambda e: self._mulai('UKUR'))
        self.b_reset.on_clicked(self._reset_bias)

        self.timer = self.fig.canvas.new_timer(interval=200)
        self.timer.add_callback(self.update)
        self.timer.start()
        self._last_analisis = 0
        self.res = {}
        self._feet_abs = None

    # ---- util
    def _muat_bias(self):
        try:
            return json.load(open(F_BIAS))['bias_ms'] / 1e3
        except Exception:
            return 0.0

    def _set_dL(self, s):
        try:
            v = float(s.replace(',', '.'))
            assert 10 < v < 200
            self.dL_cm = v
        except Exception:
            self.dL_cm = None
            self.src.status = 'ΔL tidak valid (isi 10-200 cm)'

    def _reset_bias(self, _):
        self.bias_s = 0.0
        json.dump({'bias_ms': 0.0, 'waktu': datetime.now().isoformat()}, open(F_BIAS, 'w'))
        self.src.status = 'Bias direset ke 0'

    def _mulai(self, mode):
        if self.mode:
            return
        if mode == 'UKUR' and not self.dL_cm:
            self.src.status = 'Isi ΔL (cm) dulu lalu tekan Enter'
            return
        with self.src.lock:
            self.src.rekam = []
        self.mode, self.t_mulai = mode, time.time()
        self.src.status = f'Merekam {mode}... jangan bergerak'

    def _selesai(self):
        with self.src.lock:
            data = np.array(self.src.rekam); self.src.rekam = None
        mode, self.mode = self.mode, None
        stamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        f_raw = os.path.join(DIR_DATA, f'{mode}_{stamp}.csv')
        with open(f_raw, 'w', newline='') as f:
            w = csv.writer(f); w.writerow(['n', 't_pc_s', 'ch1', 'ch2']); w.writerows(data.tolist())
        c1, c2 = data[:, 2], data[:, 3]
        n_hilang = int((data[-1, 0] - data[0, 0] + 1) - len(data)) if len(data) else 0
        if mode == 'K3':
            r = algo.measure(c1, c2, None, 0.0)
            if r['dt_ms'] is None:
                self.src.status = 'K3 gagal: denyut tidak terdeteksi'; return
            self.bias_s = r['dt_ms'] / 1e3
            json.dump({'bias_ms': r['dt_ms'], 'sd_ms': r['dt_sd_ms'], 'n': r['n_beat'],
                       'waktu': stamp, 'file': os.path.basename(f_raw)}, open(F_BIAS, 'w'), indent=1)
            self.hasil_akhir = f'K3: bias = {r["dt_ms"]:.2f} ± {r["dt_sd_ms"]:.2f} ms (n={r["n_beat"]})'
        else:
            r = algo.measure(c1, c2, self.dL_cm / 100, self.bias_s)
            if r['pwv'] is None:
                self.src.status = 'Pengukuran gagal: cek sinyal kedua kanal'; return
            self.hasil_akhir = (f'HASIL: Δt = {r["dt_ms"]:.1f} ± {r["dt_sd_ms"]:.1f} ms | '
                                f'PWV = {r["pwv"]:.2f} m/s | HR = {r["hr"]:.0f} bpm')
            f_hasil = os.path.join(DIR_DATA, 'hasil_pengukuran.csv')
            baru = not os.path.exists(f_hasil)
            with open(f_hasil, 'a', newline='') as f:
                w = csv.writer(f)
                if baru:
                    w.writerow(['waktu', 'file', 'dL_cm', 'bias_ms', 'dt_ms', 'dt_sd_ms', 'pwv_m_s',
                                'hr_bpm', 'n_denyut', 'n_ditolak', 'sampel_hilang'])
                w.writerow([stamp, os.path.basename(f_raw), self.dL_cm, round(self.bias_s * 1e3, 3),
                            round(r['dt_ms'], 3), round(r['dt_sd_ms'], 3), round(r['pwv'], 4),
                            round(r['hr'], 1), r['n_beat'], r['n_rej'], n_hilang])
        self.src.status = f'Tersimpan: {f_raw}'

    # ---- loop tampilan
    def update(self):
        c1, c2 = self.src.ambil(TAMPIL_S + 2)
        total_tampil = self.src.total_ambil
        if len(c1) > FS * 2:
            y1 = algo.filter_ppg(c1)[-TAMPIL_S * FS:]; y2 = algo.filter_ppg(c2)[-TAMPIL_S * FS:]
            tt = (np.arange(len(y1)) - len(y1)) / FS
            self.l1.set_data(tt, y1); self.l2.set_data(tt, y2)
            for a, y in ((self.ax1, y1), (self.ax2, y2)):
                lo, hi = np.percentile(y, [1, 99]); pad = 0.15 * (hi - lo + 1)
                a.set_ylim(lo - pad, hi + pad)

        now = time.time()
        if now - self._last_analisis > 1.0:          # analisis jendela berjalan tiap 1 s
            self._last_analisis = now
            a1, a2 = self.src.ambil(JENDELA_S)
            dL = self.dL_cm / 100 if self.dL_cm else None
            self.res = algo.measure(a1, a2, dL, self.bias_s)
            self._feet_abs = None
            if self.res.get('y1') is not None:       # simpan kaki dlm nomor sampel absolut
                awal = self.src.total_ambil - len(a1)
                self._feet_abs = (awal + self.res['feet1'] * FS, awal + self.res['feet2'] * FS)

        if getattr(self, '_feet_abs', None) is not None and len(c1) > FS * 2:   # penanda kaki
            y1d, y2d = np.asarray(self.l1.get_ydata()), np.asarray(self.l2.get_ydata())
            for m, fa, yd in ((self.m1, self._feet_abs[0], y1d), (self.m2, self._feet_abs[1], y2d)):
                f = (fa - total_tampil) / FS
                f = f[(f > -TAMPIL_S) & (f < 0)]
                i = np.clip((f * FS + len(yd)).astype(int), 0, len(yd) - 1)
                m.set_data(f, yd[i] if len(yd) else [])

        r = self.res or {}
        fmt = lambda v, f: (f % v) if v is not None else '  --'
        fs = self.src.fs_aktual()
        lines = [
            f'Δt   : {fmt(r.get("dt_ms"), "%6.1f")} ms',
            f'PWV  : {fmt(r.get("pwv"), "%6.2f")} m/s',
            f'HR   : {fmt(r.get("hr"), "%6.0f")} bpm',
            '',
            f'ΔL   : {fmt(self.dL_cm, "%6.1f")} cm',
            f'bias : {self.bias_s * 1e3:6.2f} ms',
            f'denyut ok/tolak: {r.get("n_beat", 0)}/{r.get("n_rej", 0)}',
            f'fs   : {fmt(fs, "%6.1f")} Hz',
            f'hilang: {self.src.hilang} sampel',
        ]
        if self.mode:
            sisa = REKAM_S - (now - self.t_mulai)
            lines += ['', f'● REKAM {self.mode}: {max(sisa, 0):4.1f} s']
            if sisa <= 0:
                self._selesai()
        self.txt.set_text('\n'.join(lines))
        self.txt_status.set_text((self.hasil_akhir + '   |   ' if self.hasil_akhir else '') + self.src.status)
        self.fig.canvas.draw_idle()


def main():
    ap = argparse.ArgumentParser(description='GUI PWV 2-Titik')
    ap.add_argument('--port', help='port serial ESP32, mis. COM5 atau /dev/ttyUSB0')
    ap.add_argument('--baud', type=int, default=921600)
    ap.add_argument('--demo', action='store_true', help='pakai sinyal sintetis')
    a = ap.parse_args()
    if a.demo:
        src, lab = SumberDemo(), 'DEMO (sintetis, Δt = 85 ms)'
    elif a.port:
        src, lab = SumberSerial(a.port, a.baud), a.port
    else:
        try:
            from serial.tools import list_ports
            print('Port tersedia:', [p.device for p in list_ports.comports()])
        except ImportError:
            print('pip install pyserial')
        ap.error('isi --port atau --demo')
    App(src, lab)
    plt.show()
    src.jalan = False


if __name__ == '__main__':
    main()
