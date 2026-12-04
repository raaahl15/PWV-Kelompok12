# Langkah Perakitan Breadboard — PPG 2 Kanal v1 (WO-004)

> Mengacu ke `DESAIN_RANGKAIAN_v1.md` dan `schematic/PPG_1kanal_v1.png`. Baterai/PSU **dicabut** selama merakit.

## Patokan
- **TL082:** takik (lekukan) menghadap kiri → baris bawah kiri→kanan = pin **1, 2, 3, 4**; baris atas kanan→kiri = pin **5, 6, 7, 8**.
  1 OUT A · 2 IN−A · 3 IN+A · 4 V− · 5 IN+B · 6 IN−B · 7 OUT B · 8 V+
- **Elektrolit:** kaki panjang = **+**, sisi bergaris = **−**.
- **LED:** kaki panjang = anoda (+). **Dioda 1N4148:** sisi bergelang = katoda.
- **Rel breadboard:** atas merah = **+9 V**, atas biru = **GND**; bawah merah = **3V3**, bawah biru = **GND**. Satu baris kosong ditandai **−9 V**.

## A. ESP32
1. Pasang ESP32 di ujung breadboard.
2. Pin **GND** ESP32 → rel biru bawah.
3. Pin **3V3** ESP32 → rel merah bawah. (Jangan pakai 5V/VIN.)
4. Sambungkan rel biru atas ↔ rel biru bawah (GND bersama).

## B. Catu ±9 V (belum dicolok)
5. Baterai 1 (+) → rel merah atas (**+9 V**).
6. Baterai 1 (−) **dan** Baterai 2 (+) → rel biru atas (**GND**).
7. Baterai 2 (−) → baris bertanda **−9 V**.
(PSU simetris lab: +V → rel merah atas, COM → GND, −V → baris −9 V.)

## C. TL082 #1 (CH1)
8. Tancapkan melintang parit tengah, takik ke kiri.
9. Pin **8** → +9 V. Pin **4** → −9 V.
10. Kapasitor 100 nF: pin 8 ↔ GND. Kapasitor 100 nF: pin 4 ↔ GND.
11. Pin **3** → GND. Pin **5** → GND.

## D. Tahap 1 — TIA (pin 1–2)
12. Photodiode: **katoda → pin 2**, **anoda → GND** (pakai kabel ke sensor di jari).
13. Resistor **470 kΩ** antara pin 2 dan pin 1.
14. Kapasitor **22 nF** antara pin 2 dan pin 1 (paralel dengan 470 kΩ).

## E. Tahap 2 — Band-pass (pin 6–7)
15. Elektrolit **100 µF**: kaki **+ → pin 1**, kaki − → baris kosong **X**.
16. Resistor **10 kΩ**: baris X → pin 6.
17. Resistor **1 MΩ** antara pin 6 dan pin 7.
18. Kapasitor **15 nF** antara pin 6 dan pin 7.

## F. Tahap 3 — ke ESP32
19. Elektrolit **47 µF**: kaki **− → pin 7**, kaki + → baris kosong **Y**.
20. Resistor **100 kΩ**: Y → rel 3V3. Resistor **100 kΩ**: Y → GND.
21. Resistor **1 kΩ**: Y → baris kosong **Z**.
22. Kabel: Z → **GPIO34**.
23. 1N4148 #1: anoda di Z, **katoda (gelang) → 3V3**. 1N4148 #2: **katoda (gelang) di Z**, anoda → GND. (Tidak ada dioda → ganti 1 kΩ langkah 21 dengan 10 kΩ.)

## G. LED IR
24. Resistor **390 Ω**: +9 V → kaki panjang LED IR. Kaki pendek → GND.
25. Pasang LED IR & photodiode di jepitan jari (LED di atas kuku, PD di bantalan), tutup lakban hitam.

## H. Cek sebelum nyala
26. Multimeter mode kontinuitas: **+9 V, −9 V, GND, 3V3 tidak saling tersambung**.
27. Ulang cek arah: TL082 (takik), elektrolit (+), photodiode (katoda ke pin 2).
28. Colok USB ESP32 dulu, lalu baterai. Mematikan: baterai dulu, lalu USB.

## I. Uji tegangan (jari terpasang)
| Titik | Harus | Kalau tidak |
|---|---|---|
| Pin 8 / pin 4 | +9 V / −9 V | Cek baterai & kabel |
| LED IR | Terlihat ungu di kamera HP | Cek arah LED |
| Pin 1 | DC 0,5–5 V | ≈ +7 V → 470 kΩ ganti 220 kΩ · < 50 mV → ganti 1 MΩ / cek arah PD |
| Pin 7 | Denyut ±0,5–1,5 V sekitar 0 V (tunggu 5 detik) | Terpotong → 10 kΩ ganti 22 kΩ |
| GPIO34 | Sekitar 1,65 V | Cek pembagi 100 kΩ |

## J. CH2
29. Ulangi C–G dengan **TL082 #2**, LED IR #2, photodiode #2, komponen bernilai sama.
30. Langkah 22 diganti: Z → **GPIO35**.
