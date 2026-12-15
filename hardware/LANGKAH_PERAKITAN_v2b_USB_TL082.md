# Langkah Perakitan v2b — TL082 + daya USB (tanpa baterai)

TL082 tidak bisa jalan di 5 V tunggal (masukan butuh ≥ 3–4 V dari rel negatif).
Solusi: **ICL7660** (charge pump) membuat **−5 V dari 5 V USB** → TL082 dapat catu ±5 V.
Rangkaian sinyal **sama dengan v1.1** (acuan GND); hanya catu dan resistor LED yang berubah.

Langkah A (rel 5 V / 3V3 / GND) sama seperti v2. **Langkah B (VREF) tidak dipakai** — cabut komponen kolom 10.

## B'. Catu −5 V (ICL7660 / TC7660 / MAX1044)
Pin ICL7660 (takik ke kiri): 1 NC · 2 CAP+ · 3 GND · 4 CAP− · 5 VOUT(−5 V) · 6 LV · 7 OSC · 8 V+
1. Tancapkan melintang parit (mis. kolom 3–6), takik ke kiri.
2. Pin 8 → rel 5 V. Pin 3 → GND. Pin 1, 6, 7 dibiarkan kosong.
3. Elektrolit 10 µF: **+ di pin 2**, − di pin 4.
4. Elektrolit 10 µF: **+ di GND**, **− di pin 5** (terbalik! karena pin 5 negatif).
5. Lajur pin 5 = **lajur −5 V**. Cek: pin 5 ≈ −4,5 s/d −5 V.

## C. TL082 CH1 — catu
6. TL082 melintang parit, takik ke kiri. Pin 8 → rel 5 V. Pin 4 → lajur −5 V.
7. 100 nF: pin 8 ↔ GND. 100 nF: pin 4 ↔ GND. Pin 3 → GND.
## D. TIA: photodiode katoda→pin 2, anoda→GND; 100 kΩ dan 100 nF pin 2↔1.
## E. Penguat: 10 µF (+pin 1, −pin 5); 100 kΩ pin 5→GND; 100 kΩ dan 100 nF pin 6↔7; 1 kΩ pin 6→GND.
## F. Ke ESP32: 10 µF (−pin 7, +Y); 100 kΩ Y→3V3; 100 kΩ Y→GND; 1 kΩ Y→Z; 1N4148 Z→3V3 (gelang di 3V3), GND→Z (gelang di Z); Z→GPIO34.
## G. LED IR: 220 Ω dari rel 5 V → kaki panjang LED; kaki pendek → GND.
## H. CH2: ulangi C–G, TL082 kedua, pin 4 ke lajur −5 V yang sama, Z2 → GPIO35.

## Uji
| Titik | Harus |
|---|---|
| ICL7660 pin 5 | −4,5 … −5 V |
| TL082 pin 8 / pin 4 | +5 V / ≈ −4,7 V |
| Pin 1 | 0,2 … 3 V (≈ 0 → PD terbalik; > 3,5 V mentok → Rf1 47 kΩ) |
| Pin 7 | rata-rata ≈ 0 V, berdenyut (mentok → Rg 2,2 kΩ) |
| GPIO34/35 | ≈ 1,65 V |
