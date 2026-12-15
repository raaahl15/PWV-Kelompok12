# Cara Pakai Kode Final — PWV 2-Titik (Kelompok 2)

## 1. Upload firmware ke ESP32
1. Buka `firmware/pwv_final/pwv_final.ino` di Arduino IDE.
2. Board: **ESP32 Dev Module**, pilih port, Upload.
3. Cek (opsional): Serial Monitor **921600 baud** → muncul baris `n,ch1,ch2`. **Tutup Serial Monitor/Plotter** sebelum menjalankan GUI (port cuma bisa dipakai satu program).

## 2. Siapkan Python di laptop (sekali saja)
```
pip install -r software/requirements.txt
```

## 3. Jalankan GUI
```
cd software/gui
python pwv_gui.py --demo          # coba tanpa alat dulu
python pwv_gui.py --port COM5     # Windows (cek di Device Manager)
python pwv_gui.py --port /dev/ttyUSB0   # Linux  (Mac: /dev/cu.usbserial-xxxx)
```

## 4. Urutan pengukuran
| Langkah | Yang dilakukan |
|---|---|
| **K3** | Jepit CH1 & CH2 di **jari yang sama/bersebelahan** (sinyal sama) → klik **Kalibrasi K3 (30 s)** → bias tersimpan otomatis di `data_rekaman/bias_k3.json`. Ulang 5–10× untuk tabel. |
| **ΔL (K5)** | Ukur L_kaki − L_tangan pakai pita (3×), isi di kotak **ΔL (cm)**, tekan **Enter**. |
| **Ukur (K6)** | CH1 jari tangan, CH2 jari kaki, subjek diam → **Rekam 30 s**. Ulang 5× per subjek. |
| **K7** | Rekam lagi sambil kondisi gangguan (lampu nyala, napas dalam, gerak sedikit). |

Semua rekaman tersimpan di `software/gui/data_rekaman/`:
- `K3_*.csv` / `UKUR_*.csv` → data mentah (`n, t_pc_s, ch1, ch2`)
- `hasil_pengukuran.csv` → ringkasan tiap pengukuran (Δt, PWV, HR, dll.)

## 5. Olah untuk tabel laporan
```
cd software/processing
python analisis_csv.py ../gui/data_rekaman/K3_*.csv                           # bias K3: rata-rata ± SD
python analisis_csv.py ../gui/data_rekaman/UKUR_2026121*.csv --dL 60 --bias 1.3   # K6: PWV ± SD, CV
```
Kolom `fs(Hz)` = laju cuplik aktual (**K2**), `hilang` = sampel yang hilang.

## Troubleshoot
- **GUI datar / tidak ada denyut** → cek LED IR nyala (kamera HP), tutup sensor pakai kain hitam, cek tegangan GPIO ≈ 1,65 V saat diam.
- **"Port busy / Access denied"** → tutup Arduino Serial Monitor/Plotter.
- **Sampel hilang banyak** → pakai kabel USB data yang pendek, tutup aplikasi lain.
- **PWV aneh (<3 atau >20 m/s)** → cek ΔL (cm, bukan m), cek CH1/CH2 tidak tertukar, ulang K3.

---
## ALTERNATIF: Arduino saja (tanpa Python)
Upload `firmware/pwv_arduino_saja/pwv_arduino_saja.ino`. Semua hitungan dilakukan di ESP32.
Buka **Serial Monitor, 115200 baud, "Newline"**, lalu ketik:

| Perintah | Fungsi |
|---|---|
| `L60` | set ΔL = 60 cm (tersimpan di flash) |
| `k` | kalibrasi K3 30 s (CH1 & CH2 di jari yang sama) → bias tersimpan |
| `b0` | reset bias |
| `p` | mode plotter → tutup Monitor, buka **Tools → Serial Plotter** |
| `m` | mode monitor → tampil per denyut: `dt`, `dt median ± SD`, `PWV`, `HR` |

Kekurangan dibanding GUI Python: tidak menyimpan data mentah CSV. Untuk laporan, salin/screenshot output Serial Monitor
(atau pakai versi Python bila sempat).
