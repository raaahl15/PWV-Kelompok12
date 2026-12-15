# Langkah Perakitan v2 — Tanpa Baterai (daya dari USB laptop)

> Op-amp **LM358** (pin sama dengan TL082), catu **5 V dari pin VIN ESP32**. TL082 tidak dipakai (butuh catu ≥ ±5 V).
> Titik tengah sinyal = **Vref 1,65 V** (pengganti GND di sisi masukan op-amp).
> **Laptop jalankan pakai baterai (charger dicabut)** saat mengukur: lebih aman untuk subjek dan noise 50 Hz berkurang.

## Komponen
| Komponen | Jumlah | Keterangan |
|---|---|---|
| LM358 | 2 | 1 per kanal |
| Resistor 1 kΩ | 2 + 4 | 2 untuk Vref (dipakai bersama), 2 per kanal (Rg, seri ADC) |
| Resistor 100 kΩ | 5 per kanal | Rf1, Rb, Rf2, bias atas, bias bawah |
| Resistor 220 Ω | 1 per kanal | LED IR (≈ 16 mA). Tidak ada → 2× 470 Ω paralel / 150 Ω |
| Kapasitor 100 nF | 3 per kanal + 1 | Cf1, Cf2, decoupling; +1 di Vref |
| Elektrolit 10 µF | 2 per kanal + 1 | Cin, Cc; +1 di Vref |
| 1N4148 | 2 per kanal | pelindung ADC |
| LED IR + photodiode | 1 pasang per kanal | |

## Patokan
- LM358 takik ke kiri: bawah kiri→kanan = pin **1 2 3 4**, atas kanan→kiri = pin **5 6 7 8**.
  1 OUT A · 2 IN−A · 3 IN+A · 4 **GND** · 5 IN+B · 6 IN−B · 7 OUT B · 8 **+5 V**
- Elektrolit: kaki panjang = +. Photodiode: kaki pendek = katoda. 1N4148: gelang = katoda.

## A. Rel daya (USB dicabut saat merakit)
1. Rel merah atas = **5 V** ← pin **VIN** (atau "5V") ESP32.
2. Rel merah bawah = **3V3** ← pin **3V3** ESP32.
3. Kedua rel biru = **GND** ← pin GND ESP32. Sambung biru atas ↔ biru bawah.
4. 100 nF + elektrolit 10 µF di rel 5 V ↔ GND (kaki + ke 5 V).

## B. Vref 1,65 V (sekali, dipakai CH1 & CH2)
5. Pilih lajur kosong, tandai **VREF**.
6. Resistor 1 kΩ: 3V3 → VREF. Resistor 1 kΩ: VREF → GND.
7. Elektrolit 10 µF: **+ ke VREF**, − ke GND. Kapasitor 100 nF: VREF ↔ GND.

## C. LM358 CH1 — catu
8. Tancapkan melintang parit, takik ke kiri.
9. Pin **8 → 5 V**. Pin **4 → GND**. 100 nF: pin 8 ↔ GND.
10. Pin **3 → VREF**.

## D. Tahap 1 — TIA
11. Photodiode: **kaki pendek (katoda) → pin 2**, kaki panjang (anoda) → **VREF**.
12. 100 kΩ: pin 2 ↔ pin 1.  13. 100 nF: pin 2 ↔ pin 1.

## E. Tahap 2 — HPF + penguat 101×
14. Elektrolit 10 µF: **+ → pin 1**, − → pin 5.
15. 100 kΩ: pin 5 → **VREF**.
16. 100 kΩ: pin 6 ↔ pin 7.  17. 100 nF: pin 6 ↔ pin 7.
18. 1 kΩ: pin 6 → **VREF**.

## F. Tahap 3 — ke ESP32 (sama seperti v1.1)
19. Elektrolit 10 µF: **− → pin 7**, + → lajur Y.
20. 100 kΩ: Y → 3V3. 100 kΩ: Y → GND.
21. 1 kΩ: Y → lajur Z.
22. 1N4148 #1: kaki polos di Z, gelang → 3V3. 1N4148 #2: gelang di Z, kaki polos → GND.
23. Kabel Z → **GPIO34**.

## G. LED IR
24. 220 Ω: rel 5 V → kaki panjang LED IR. Kaki pendek → GND.
25. Jepitan jari: LED di atas kuku, photodiode di bantalan, tutup hitam.

## H. CH2
26. Ulangi C–G dengan LM358 kedua (VREF sama), lajur Y2/Z2 baru, **Z2 → GPIO35**.

## I. Cek & uji
27. Mode bunyi: 5 V, 3V3, GND tidak saling bunyi.
28. Colok USB. Ukur:

| Titik | Harus | Kalau tidak |
|---|---|---|
| Pin 8 | 4,5–5 V | Cek kabel VIN |
| VREF | ≈ 1,65 V | Cek 2× 1 kΩ |
| Pin 1 | 1,65–3,3 V (naik saat jari terpasang) | = 1,65 V → photodiode terbalik · > 3,4 V mentok → Rf1 ganti 47 kΩ / 22 kΩ |
| Pin 7 | ≈ 1–2,5 V, berdenyut | Mentok 0 V atau ~3,5 V → Rg (pin 6) ganti 2,2 kΩ |
| GPIO34/35 | ≈ 1,65 V | Cek bias 100 kΩ |
| LED IR | ungu di kamera HP | Balik arah LED |

29. Upload `pwv_arduino_saja.ino` (tidak perlu diubah), Serial Monitor 115200, ketik `p` → Serial Plotter.
