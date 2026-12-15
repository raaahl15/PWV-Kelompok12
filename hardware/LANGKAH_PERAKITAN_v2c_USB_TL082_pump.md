# Langkah Perakitan v2c — TL082 + daya USB, tanpa baterai, tanpa ICL7660

Catu TL082: **+5 V (VIN)** dan **≈ −2 V** dari charge pump yang digerakkan PWM 20 kHz ESP32 (GPIO25).
Masukan op-amp diacu ke **VREF 1,65 V** (langkah B) supaya jauh dari rel negatif.
Firmware `pwv_arduino_saja.ino` / `pwv_final.ino` sudah menyalakan PWM di GPIO25 otomatis.
Status: **eksperimental** (TL082 bekerja di catu total ≈ 7 V, di bawah kondisi datasheet). Kalau gagal → LM358 atau baterai.

Langkah **A** (rel 5 V / 3V3 / GND) dan **B** (VREF di kolom 10) tetap dipakai.

## B2. Charge pump −2 V (2× 1N4148, 2× elektrolit 10 µF)
Pilih 2 lajur kosong: **N** dan **NEG**.
1. Kabel: **GPIO25** ESP32 → lajur kosong **P**.
2. Elektrolit 10 µF (C1): kaki **+ di P**, kaki − di **N**.
3. 1N4148 (D1): kaki polos di **N**, **gelang ke GND**.
4. 1N4148 (D2): kaki polos di **NEG**, **gelang di N**.
5. Elektrolit 10 µF (C2): kaki **+ di GND**, kaki **− di NEG**.
6. Lajur **NEG = −2 V** (hanya ada saat sketch sudah jalan).

## C. TL082 CH1 — catu
7. Pin 8 → rel 5 V. **Pin 4 → NEG**. 100 nF: pin 8 ↔ GND, 100 nF: pin 4 ↔ GND.
8. **Pin 3 → VREF.**
## D. TIA
9. Photodiode: kaki pendek (katoda) → pin 2, kaki panjang (anoda) → **VREF**.
10. 100 kΩ dan 100 nF, masing-masing pin 2 ↔ pin 1.
## E. Penguat 101×
11. Elektrolit 10 µF: + → pin 1, − → pin 5.  12. 100 kΩ: pin 5 → **VREF**.
13. 100 kΩ dan 100 nF, masing-masing pin 6 ↔ pin 7.  14. 1 kΩ: pin 6 → **VREF**.
## F. Ke ESP32 (sama seperti v1.1)
15. Elektrolit 10 µF: − → pin 7, + → lajur Y.  16. 100 kΩ Y→3V3, 100 kΩ Y→GND.
17. 1 kΩ Y→Z.  18. 1N4148: Z→3V3 (gelang di 3V3) dan GND→Z (gelang di Z).  19. Z → GPIO34.
   (Dioda kurang? Lewati langkah 18, ganti 1 kΩ langkah 17 dengan 10 kΩ.)
## G. LED IR
20. 220 Ω (atau 2× 470 Ω paralel): rel 5 V → kaki panjang LED. Kaki pendek → GND.
## H. CH2
21. Ulangi C–G dengan TL082 kedua: pin 4 ke NEG yang sama, VREF sama, lajur Y2/Z2 baru, Z2 → **GPIO35**.

## Uji (setelah sketch di-upload)
| Titik | Harus | Kalau tidak |
|---|---|---|
| NEG | −1,6 … −2,3 V | 0 V → sketch belum jalan / cek GPIO25 · positif → dioda terbalik |
| VREF | ≈ 1,65 V | cek 2× 1 kΩ |
| Pin 1 | 1,65 … 3,3 V | = 1,65 V → PD terbalik · mentok > 3,3 V → Rf1 47 kΩ |
| Pin 7 | ≈ 1 … 2,5 V berdenyut | mentok → Rg 2,2 kΩ |
| GPIO34/35 | ≈ 1,65 V | cek bias 100 kΩ |
