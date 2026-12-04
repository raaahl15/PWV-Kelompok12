# Desain Rangkaian PPG 2 Kanal — v1 (WO-003)

> 2026-12-04 · Disusun: Rahul + Rakai · Status: **draf untuk dirakit & diuji di breadboard**
> Komponen yang tersedia: ESP32, LED IR, photodiode, TL082, LED warna, resistor.
> Skematik 1 kanal: `schematic/PPG_1kanal_v1.png` (CH2 = salinan identik CH1).

## 1. Arsitektur
Per kanal: **LED IR → jari → photodiode → Tahap 1 TIA → Tahap 2 band-pass aktif → Tahap 3 level shift → ADC ESP32**.
CH1 = jari tangan → GPIO34, CH2 = jari kaki → GPIO35 (keduanya ADC1, aman dipakai bareng WiFi).
Satu kanal memakai **1 IC TL082** (U1A = TIA, U1B = band-pass) → total **2 IC TL082**.

## 2. Catu daya
- TL082 **tidak bisa** dari 3,3 V/5 V ESP32 (butuh ≥ ±5 V, input tidak boleh dekat rel negatif).
- Pakai **±9 V**: power supply lab simetris, atau 2 baterai 9 V (B1+ → +9 V; B1− disambung B2+ → **GND**; B2− → −9 V).
- **GND rangkaian wajib disambung ke GND ESP32.**
- TL082: pin 8 → +9 V, pin 4 → −9 V, kapasitor 100 nF dari pin 8 ke GND dan pin 4 ke GND (dekat IC).
- Pinout TL082: 1 OUT A · 2 IN−A · 3 IN+A · 4 V− · 5 IN+B · 6 IN−B · 7 OUT B · 8 V+.

## 3. Nilai komponen (per kanal)

| Tahap | Komponen | Nilai | Perhitungan / fungsi |
|---|---|---|---|
| LED | R_LED | 390 Ω (dari +9 V) | I = (9 − 1,3)/390 ≈ 20 mA. Sinyal kecil → 270 Ω; jenuh → 680 Ω–1 kΩ |
| 1. TIA | Rf1 | 470 kΩ | Vout = I_pd · Rf1. DC keluaran ideal 0,5–5 V saat jari terpasang |
| | Cf1 | 22 nF (∥ Rf1) | fc = 1/(2π·470k·22n) ≈ 15 Hz, juga mencegah osilasi |
| | PD | katoda → pin 2, anoda → GND | Mode fotovoltaik (tanpa bias), noise rendah; pin 3 → GND |
| 2. Band-pass | Cin | 100 µF elektrolit, **+ ke arah TIA** | HPF fc = 1/(2π·10k·100µ) ≈ 0,16 Hz |
| | Rin | 10 kΩ | |
| | Rf2 | 1 MΩ | Gain = −Rf2/Rin = −100 (40 dB); pin 5 → GND |
| | Cf2 | 15 nF (∥ Rf2) | LPF fc = 1/(2π·1M·15n) ≈ 10,6 Hz |
| 3. Level shift | Cc | 47 µF elektrolit, **+ ke arah ESP32** | Melepas DC; dengan bias 50 kΩ → fc ≈ 0,07 Hz |
| | Pembagi bias | 100 kΩ ke 3V3 + 100 kΩ ke GND | Titik tengah 1,65 V |
| | Rs | 1 kΩ seri ke GPIO | Batasi arus |
| | Clamp | 2× 1N4148 (ke 3V3 & ke GND) | Proteksi ADC. Kalau tidak ada dioda: Rs = 10 kΩ |

Nilai pengganti boleh, **asal CH1 dan CH2 persis sama**. Cf2 10 nF → 15,9 Hz; 22 nF → 7,2 Hz (keduanya OK).

## 4. Alasan desain (untuk Bab 1.4)
1. **Kenapa HPF dibuat rendah (0,16 Hz), bukan 0,5 Hz:** pada HR ≈ 1,2 Hz, HPF 0,5 Hz menggeser fasa ±22° (≈ 50 ms). Toleransi elektrolit ±20 % bisa bikin selisih antar-kanal ≈ 9 ms — terlalu besar dibanding Δt tangan–kaki (≈ 80–150 ms). Dengan 0,16 Hz selisihnya turun ke ≈ 3 ms. Sisa bias diukur di **uji K3** (sinyal sama ke CH1 & CH2) lalu dikoreksi di software.
2. **Baseline wander** sisa diredam oleh filter digital zero-phase di software (WO-006).
3. **LPF 10 Hz + kutub TIA 15 Hz** = anti-aliasing 2 orde untuk sampling 500 Hz, sekaligus membuang noise 50 Hz lampu.
4. **Kedua kanal identik** supaya delay rangkaian sama dan saling menghapus pada Δt. Pasangkan komponen dari kantong yang sama; ukur kapasitor dengan multimeter jika bisa.
5. **Keluaran inverting** (gain −100): gelombang terbalik, dibalik lagi di software (kalikan −1) — sama di kedua kanal.

## 5. Sensor & penempatan
- **LED IR** (850–940 nm) lebih tembus jaringan daripada LED warna; LED warna dipakai untuk indikator saja (opsional: LED hijau untuk percobaan mode reflektif).
- **Mode transmisif** (LED di atas kuku, PD di bantalan jari) memberi sinyal paling besar → disarankan pakai jepitan. Alternatif reflektif: LED & PD berdampingan, dipisah sekat hitam.
- Tutup sensor dengan **lakban/kain hitam** (cahaya lampu = noise 50 Hz).
- Cek kaki photodiode: multimeter mode dioda, probe merah di anoda → ±0,3–0,7 V.

## 6. Urutan uji di breadboard (1 kanal dulu, baru gandakan)
1. Catu ±9 V nyala, ukur pin 8 = +9 V, pin 4 = −9 V.
2. LED IR nyala (lihat lewat kamera HP).
3. **TIA (pin 1):** tanpa jari ≈ beberapa ratus mV; jari terpasang + gelap → DC 0,5–5 V. Jenuh (≈ +7 V) → turunkan Rf1 (220k/100k) atau naikkan R_LED. Terlalu kecil (< 50 mV) → naikkan Rf1 (1 MΩ).
4. **Band-pass (pin 7):** tunggu ±5 detik (settling), muncul denyut ±0,5–1,5 V di sekitar 0 V. Clipping → Rin 22 kΩ (lalu Cin 47 µF agar fc tetap ≈ 0,15 Hz) atau turunkan Rf2.
5. **GPIO:** sinyal di sekitar 1,65 V, tidak keluar 0,2–3,1 V.
6. Rakit CH2 identik, lalu uji K3 (kedua sensor di jari yang sama → Δt seharusnya ≈ 0).

## 7. ESP32
- ADC1: GPIO34 (CH1), GPIO35 (CH2) — input-only, ADC1 tidak bentrok dengan WiFi.
- `analogSetAttenuation(ADC_11db)` (rentang ±0–3,1 V), resolusi 12 bit, sampling ≥ 500 Hz per kanal via timer (WO-005).

## 8. BOM untuk 2 kanal

| Komponen | Jumlah |
|---|---|
| TL082 | 2 |
| LED IR | 2 |
| Photodiode | 2 |
| Resistor 390 Ω, 470 kΩ, 10 kΩ, 1 MΩ, 1 kΩ | masing-masing 2 |
| Resistor 100 kΩ | 4 |
| Kapasitor 22 nF, 15 nF | masing-masing 2 |
| Kapasitor 100 nF (decoupling) | 4 |
| Elektrolit 100 µF, 47 µF (≥ 16 V) | masing-masing 2 |
| Dioda 1N4148 | 4 (opsional) |
| Catu ±9 V (PSU lab / 2 baterai 9 V + konektor) | 1 set |
| Breadboard, kabel jumper, lakban hitam, jepitan jari | secukupnya |

## 9. Revisi v1.1 (2026-12-04) — menyesuaikan komponen yang ada
Kapasitor tersedia hanya 100 nF, 4,7 µF, 10 µF; resistor 470 kΩ tidak ada. Tahap 2 diubah jadi **non-inverting** supaya HPF tetap rendah dengan kapasitor 10 µF.

| Tahap | Komponen | Nilai | Hasil |
|---|---|---|---|
| 1. TIA (U1A) | Rf1 ∥ Cf1 antara pin 2–1 | 100 kΩ ∥ 100 nF | fc ≈ 15,9 Hz |
| 2. HPF pasif | Cin pin 1 → pin 5 (+ ke pin 1); R pin 5 → GND | 10 µF; 100 kΩ | fc ≈ 0,16 Hz |
| 2. Non-inverting (U1B) | Rf2 ∥ Cf2 antara pin 7–6; Rg pin 6 → GND | 100 kΩ ∥ 100 nF; 1 kΩ | Gain 1 + 100k/1k = 101, LPF ≈ 15,9 Hz |
| 3. Level shift | Cc (− ke pin 7, + ke ESP32); bias & proteksi tetap | 10 µF | fc ≈ 0,32 Hz |

Penguatan total ≈ 4,6× lebih kecil dari v1. Sinyal kecil → Rg 470 Ω / 220 Ω, atau Rf1 220 kΩ (fc TIA 7 Hz). Gelombang tidak terbalik lagi.
