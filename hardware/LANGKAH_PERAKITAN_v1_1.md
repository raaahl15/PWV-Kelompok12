# Langkah Perakitan FINAL — PPG 2 Kanal v1.1

> Skematik: `schematic/PPG_1kanal_v1_1.png`. **Baterai dan USB dicabut selama merakit.**
> "Lajur" = satu deret 5 lubang yang tersambung di breadboard (tegak lurus parit tengah).
> "Lajur kosong X/Y/Z" = pilih lajur yang belum dipakai apa pun, beri tanda selotip.

## Komponen per kanal (×2 untuk CH1 dan CH2)
| Komponen | Jumlah/kanal | Kode warna |
|---|---|---|
| TL082 | 1 | — |
| Resistor 100 kΩ | 4 (Rf1, Rb, Rf2, + 2 bias → total 5) | coklat-hitam-kuning |
| Resistor 1 kΩ | 2 (Rg, seri ADC) | coklat-hitam-merah |
| Resistor 390 Ω | 1 (LED) | oranye-putih-coklat |
| Kapasitor 100 nF (104) | 4 (Cf1, Cf2, 2 decoupling) | — |
| Elektrolit 10 µF | 2 (Cin, Cc) | — |
| 1N4148 | 2 | — |
| LED IR + photodiode | 1 pasang | — |
Resistor 100 kΩ total **5 per kanal** (Rf1, Rb, Rf2, bias atas, bias bawah).

## Patokan
- **TL082** takik ke kiri: bawah kiri→kanan = pin **1 2 3 4**, atas kanan→kiri = pin **5 6 7 8**.
  1 OUT A · 2 IN−A · 3 IN+A · 4 V− · 5 IN+B · 6 IN−B · 7 OUT B · 8 V+
- **Elektrolit:** kaki panjang = **+**, sisi bergaris = **−**.
- **Photodiode/LED:** kaki panjang = anoda, kaki pendek = **katoda**.
- **1N4148:** sisi bergelang hitam = **katoda**.

## A. Rel daya
1. Rel **merah atas = +9 V**, **biru atas = GND**, **merah bawah = 3V3**, **biru bawah = GND**.
2. Kabel jumper: biru atas ↔ biru bawah (GND bersama).
3. Pilih satu lajur kosong di ujung breadboard, tandai **−9 V**.

## B. ESP32
4. Pasang ESP32 di breadboard (atau terpisah pakai jumper).
5. **GND** ESP32 → rel biru bawah. **3V3** ESP32 → rel merah bawah. (Jangan pakai VIN/5V.)

## C. Baterai ±9 V (sambungkan kabelnya, JANGAN colok dulu)
6. Baterai 1 (+) → rel merah atas (+9 V).
7. Baterai 1 (−) **dan** Baterai 2 (+) → rel biru atas (GND).
8. Baterai 2 (−) → lajur **−9 V**.

## D. TL082 CH1 — catu
9. Tancapkan TL082 melintang parit tengah, takik ke kiri.
10. Pin **8** → +9 V. Pin **4** → lajur −9 V.
11. 100 nF: pin 8 ↔ GND. 100 nF: pin 4 ↔ GND. (Dekat IC.)
12. Pin **3** → GND.

## E. Tahap 1 — TIA (sisi kiri IC: pin 1, 2)
13. **Photodiode:** kaki pendek (**katoda**) → **pin 2**, kaki panjang (anoda) → **GND**. Pakai kabel panjang ke jepitan jari.
14. Resistor **100 kΩ** (Rf1): pin 2 ↔ pin 1.
15. Kapasitor **100 nF** (Cf1): pin 2 ↔ pin 1 (sejajar dengan resistor tadi).

## F. Tahap 2 — HPF + penguat 101× (sisi kanan IC: pin 5, 6, 7)
16. Elektrolit **10 µF** (Cin): kaki **+ → pin 1**, kaki **− → pin 5**.
17. Resistor **100 kΩ** (Rb): pin 5 → GND.
18. Resistor **100 kΩ** (Rf2): pin 6 ↔ pin 7.
19. Kapasitor **100 nF** (Cf2): pin 6 ↔ pin 7.
20. Resistor **1 kΩ** (Rg): pin 6 → GND.

## G. Tahap 3 — geser ke 1,65 V → ESP32
21. Elektrolit **10 µF** (Cc): kaki **− → pin 7**, kaki **+ → lajur kosong Y**.
22. Resistor **100 kΩ**: lajur Y → rel 3V3.
23. Resistor **100 kΩ**: lajur Y → GND.
24. Resistor **1 kΩ**: lajur Y → lajur kosong **Z**.
25. 1N4148 #1: kaki polos di Z, **gelang → 3V3**.
26. 1N4148 #2: **gelang di Z**, kaki polos → GND.
27. Kabel: lajur Z → **GPIO34**.

## H. LED IR CH1
28. Resistor **390 Ω**: +9 V → kaki panjang LED IR. Kaki pendek LED → GND.
29. Jepitan jari: LED IR di atas kuku, photodiode di bantalan jari, saling berhadapan. Bungkus lakban/kain hitam.

## I. CH2 (jari kaki)
30. Ulangi **D–H** dengan TL082 kedua, komponen yang sama, lajur Y2 dan Z2 yang berbeda.
31. Langkah 27 diganti: lajur Z2 → **GPIO35**.

## J. Cek sebelum nyala
32. Multimeter mode bunyi: **+9 V, −9 V, GND, 3V3 tidak boleh saling bunyi**.
33. Cek arah: takik TL082, kaki + elektrolit, katoda photodiode ke pin 2, gelang dioda.
34. Nyalakan: **USB dulu, lalu baterai**. Matikan: **baterai dulu, lalu USB**.

## K. Uji tegangan (jari terpasang, ukur terhadap GND)
| Titik | Harus | Kalau tidak |
|---|---|---|
| Pin 8 / pin 4 | +9 V / −9 V | Cek baterai & kabel |
| LED IR | Ungu di kamera HP | Balik arah LED / cek 390 Ω |
| Pin 1 | DC 0,2–5 V | ≈ 0 V → cek arah photodiode · ≈ +7 V (jenuh) → Rf1 ganti 47 kΩ |
| Pin 7 | Rata-rata ~0 V, berdenyut (tunggu 5 s) | Mentok ±7 V → Rg ganti 2,2 kΩ · terlalu kecil → Rg ganti 470 Ω |
| Lajur Z / GPIO | ≈ 1,65 V | Cek 2× 100 kΩ bias |

## L. Program
35. Upload `firmware/pwv_arduino_saja/pwv_arduino_saja.ino`, Serial Monitor 115200, ketik `p` → Serial Plotter: harus muncul 2 gelombang denyut.
