"""Membangun HTML laporan akhir (data pengukuran 1 subjek) untuk diimpor ke Google Docs.
Jalankan dari root repo setelah software/processing/analisis_pengukuran.py:
python3 report/buat_laporan_akhir.py"""
import html, json, base64
R = json.load(open('data/simulasi/hasil_simulasi.json'))
D = json.load(open('data/processed/hasil_pengukuran.json'))
F = "font-family:'Times New Roman';"
def n(x, d=1): return f"{x:.{d}f}".replace('.', ',').replace('-', '−')
def P(text, size=12, b=False, i=False, align='justify', ls=115, sa=0, sb=0, fi=0, ind=0, raw=False, hl=False):
    st = f"{F}font-size:{size}pt;line-height:{ls}%;text-align:{align};margin-top:{sa}pt;margin-bottom:{sb}pt;margin-left:{ind}pt;text-indent:{fi}pt;"
    t = text if raw else html.escape(text)
    sp = f"{F}font-size:{size}pt;" + ("font-weight:bold;" if b else "font-weight:normal;") + ("font-style:italic;" if i else "") + ("background-color:#fff2cc;" if hl else "")
    return f'<p style="{st}"><span style="{sp}">{t}</span></p>\n'
def H(level, text):
    size = {1: 14.4, 2: 17.28, 3: 14.4}[level]; al = 'center' if level == 1 else 'left'
    sa = {1: 0, 2: 18, 3: 14}[level]; sb = {1: 20, 2: 8, 3: 6}[level]
    t = '<br>'.join(html.escape(x) for x in text.split('\n'))
    return f'<h{level} style="{F}font-size:{size}pt;line-height:115%;text-align:{al};margin-top:{sa}pt;margin-bottom:{sb}pt;"><span style="{F}font-size:{size}pt;font-weight:bold;color:#000000;">{t}</span></h{level}>\n'
NOTE = lambda t: P('[' + t + ']', size=10, i=True, align='left', ls=100, sa=4, sb=4, hl=True)
def BODY(t, first=False): return P(t, fi=0 if first else 18, raw=True)
CAP = lambda t: P(t, align='center', sa=4, sb=8)
EQ = lambda t: P(t, align='center', sa=6, sb=6)
def LI(items, num=False):
    return ''.join(P((f'{k+1}. ' if num else '• ') + x, fi=-18, ind=18, raw=True) for k, x in enumerate(items))
def IMG(path, w):
    b = base64.b64encode(open(path, 'rb').read()).decode()
    return f'<p style="text-align:center;margin:0;"><img src="data:image/png;base64,{b}" width="{w}"></p>\n'
def TABLE(rows, widths=None):
    o = '<table style="border-collapse:collapse;width:100%;">'
    for r, row in enumerate(rows):
        o += '<tr>'
        for c in row:
            o += f'<td style="border:1px solid #000;padding:4pt;vertical-align:top;"><p style="{F}font-size:10pt;line-height:100%;text-align:{"center" if r==0 else "left"};margin:0;"><span style="{F}font-size:10pt;{"font-weight:bold;" if r == 0 else ""}">{html.escape(str(c))}</span></p></td>'
        o += '</tr>'
    return o + '</table>\n' + P('', size=6, ls=100)
def C(k): return f'[{k}]'


TITLE = "PENGUKUR KECEPATAN GELOMBANG PULSA (PWV) 2-TITIK UNTUK KEKAKUAN PEMBULUH DARAH"
M = [("Amanda Syahla Audreya", "23/513483/TK/56423"), ("Rahul Ghulam Hidayatulloh", "23/519760/TK/57266"), ("Hanna Priscylla Adoe", "23/520117/TK/57319")]
B, K4 = R['bode'], R['K4']
K3, RS, SQ = D['k3'], D['istirahat'], D['squat']
DPWV, DDT, DHR, REG, REGS = D['beda_pwv_m_s'], D['beda_dt_ms'], D['beda_hr_bpm'], D['pwv_vs_hr'], D['pwv_vs_hr_squat']
DL = 60.0
def pv(p): return '< 0,001' if p < 0.001 else n(p, 3)
def pvh(p): return pv(p).replace('<', '&lt;')
# anggaran ketidakpastian (istirahat)
sd_beat = RS['sd_ms']['mean']; u_dt = 1.253 * sd_beat / 15 ** 0.5
u_rel_dt = 100 * u_dt / RS['dt_ms']['mean']; u_rel_L = 100 * 0.5 / DL; u_rel_b = 100 * K3['bias']['sd'] / RS['dt_ms']['mean']
u_rel = (u_rel_dt ** 2 + u_rel_L ** 2 + u_rel_b ** 2) ** 0.5; u_pwv = RS['pwv_m_s']['mean'] * u_rel / 100

o = '<html><head><meta charset="utf-8"></head><body>\n'
# ---------------- COVER ----------------
o += P('LAPORAN AKHIR UJIAN AKHIR SEMESTER', b=True, align='center', ls=100)
o += P('INSTRUMENTASI MEDIS', b=True, align='center', ls=100)
o += P(TITLE, size=14.4, b=True, align='center', ls=100, sa=28)
o += P('Disusun untuk memenuhi tugas Ujian Akhir Semester', align='center', ls=100, sa=42)
o += P('mata kuliah Instrumentasi Medis', align='center', ls=100)
o += P('Topik 12 · Kelompok 2', align='center', ls=100)
o += P('[Logo UGM, lebar 5 cm: Sisipkan → Gambar]', size=10, i=True, align='center', ls=100, sa=60)
o += P('Disusun oleh Kelompok 2:', align='center', ls=100, sa=60)
for k, (nm, nim) in enumerate(M): o += P(f'{nm} ({nim})', align='center', ls=100, sa=14 if k == 0 else 0)
o += P('DEPARTEMEN TEKNIK NUKLIR DAN TEKNIK FISIKA', b=True, align='center', ls=150, sa=42)
for t in ['FAKULTAS TEKNIK', 'UNIVERSITAS GADJAH MADA', 'YOGYAKARTA', '2026']: o += P(t, b=True, align='center', ls=150)
# ---------------- ANGGOTA ----------------
o += H(1, 'DAFTAR ANGGOTA DAN PEMBAGIAN TUGAS')
o += TABLE([["No", "Nama", "NIM", "Peran", "Tugas dan kontribusi"],
            ["1", "Amanda Syahla Audreya", "23/513483/TK/56423", "Perangkat keras dan optik", "Rangkaian PPG 2 kanal, catu charge pump dan VREF, penempatan sensor dan pelindung cahaya; Bab 1.3–1.4, 2.1"],
            ["2", "Rahul Ghulam Hidayatulloh (Ketua)", "23/519760/TK/57266", "Firmware, algoritma, integrasi", "Firmware ESP32 (akuisisi, filter, deteksi kaki gelombang, Δt, PWV, HR), pengambilan data, koordinasi; Bab 2.2–2.4, Bab 4"],
            ["3", "Hanna Priscylla Adoe", "23/520117/TK/57319", "Kalibrasi, analisis, dokumentasi", "Prosedur kalibrasi K3/K5, analisis statistik, video demo, penyuntingan laporan; Bab 2.5, Bab 3"]])
o += NOTE('Sesuaikan kolom tugas dengan kontribusi akhir.')
o += H(1, 'DAFTAR ISI')
o += P('[Sisipkan daftar isi otomatis: menu Sisipkan → Daftar isi.]', size=10, i=True, align='left', ls=100)
# ---------------- BAB 1 ----------------
o += H(1, 'BAB 1\nDESKRIPSI SISTEM DAN DASAR PERANCANGAN')
o += H(2, '1.1 Latar Belakang dan Prinsip Pengukuran PWV')
o += BODY(f'Kekakuan arteri meningkat seiring usia, hipertensi, dan diabetes, dan merupakan prediktor independen kejadian kardiovaskular serta mortalitas {C(1)}, {C(2)}. Indikator kekakuan arteri yang paling banyak dipakai adalah kecepatan gelombang pulsa (<i>pulse wave velocity</i>, PWV): makin kaku dinding arteri, makin cepat gelombang tekanan merambat. Standar acuan klinis adalah PWV karotis–femoralis {C(3)}, dengan nilai normal yang bergantung pada usia dan tekanan darah {C(4)}. Karena pengukuran karotis–femoralis memerlukan tonometri dan operator terlatih, dikembangkan metode perifer yang lebih praktis, misalnya PWV brakial–pergelangan kaki {C(5)}.', first=True)
o += BODY(f'Sistem ini mengukur PWV perifer dua titik memakai fotopletismografi (PPG), yaitu deteksi perubahan volume darah mikrovaskular secara optik {C(6)}, {C(7)}. Dua sensor PPG dipasang di jari telunjuk tangan (CH1) dan ibu jari kaki (CH2). Gelombang pulsa dari jantung tiba lebih dulu di jari tangan karena lintasannya lebih pendek. PWV dihitung dari selisih panjang lintasan dan selisih waktu tiba (<i>time difference of arrival</i>, TDOA):')
o += EQ('PWV = ΔL / Δt = (L_kaki − L_tangan) / (t_foot,CH2 − t_foot,CH1)          (1.1)')
o += BODY(f'dengan L_kaki dan L_tangan jarak permukaan tubuh dari takik suprasternal ke titik sensor (m), dan t_foot waktu kaki (<i>foot</i>) gelombang di tiap kanal (s). Kaki gelombang dipakai sebagai titik acuan karena relatif tidak terpengaruh pantulan gelombang {C(8)}. Karena kecepatan gelombang juga bergantung pada tekanan darah dan denyut jantung {C(4)}, {C(15)}, sistem ini sekaligus menampilkan denyut jantung (HR).', first=True)
o += H(2, '1.2 Blok Diagram Sistem')
o += IMG('report/figures/gbr1_1_blok_diagram_v2c.png', 540)
o += CAP('Gambar 1.1: Blok diagram sistem pengukur PWV 2 titik')
o += BODY('Setiap kanal terdiri dari LED inframerah dan photodiode, penguat transimpedansi (TIA), filter band-pass aktif, dan penggeser level ke rentang ADC. Kedua kanal dibuat identik agar tunda rangkaian sama dan saling meniadakan pada Δt. Seluruh pengolahan sinyal dilakukan di ESP32: pencuplikan 500 Hz per kanal, filter digital, deteksi kaki gelombang, perhitungan Δt, PWV, dan HR. Hasilnya dikirim lewat USB ke laptop dan dibaca di Serial Monitor Arduino IDE, sedangkan bentuk gelombang dapat dilihat di Serial Plotter. Panjang lintasan ΔL dan perintah kalibrasi dimasukkan lewat papan ketik. Sistem tidak memakai baterai: semua catu berasal dari port USB laptop.', first=True)
o += H(2, '1.3 Spesifikasi Sensor dan Sistem')
o += CAP('Tabel 1.1: Spesifikasi sensor dan sistem akuisisi')
o += TABLE([["Parameter", "Nilai", "Keterangan"],
            ["Sumber cahaya", "LED IR 5 mm, 940 nm", "Penetrasi jaringan lebih dalam dari cahaya tampak [6]"],
            ["Detektor", "Photodiode 5 mm peka IR", "Mode fotovoltaik (tanpa bias), noise rendah"],
            ["Konfigurasi", "Transmisif: LED di atas kuku, photodiode di bantalan jari", "Sinyal AC lebih besar dari mode reflektif"],
            ["Arus LED", "≈ 17 mA", "(5 − 1,3) V / 220 Ω"],
            ["Penguat", "TL082 (JFET, 2 op-amp per IC), 1 IC per kanal", "Masukan impedansi tinggi, cocok untuk TIA [10]"],
            ["Catu analog", "+5 V (VIN USB) dan ≈ −2 V (charge pump)", "Masukan op-amp diacu ke VREF 1,65 V"],
            ["ADC", "ESP32 ADC1, 12 bit, atenuasi 11 dB", "GPIO34 (CH1), GPIO35 (CH2) [11]"],
            ["Laju cuplik", "500 Hz per kanal (timer micros())", "Resolusi waktu 2 ms; kaki gelombang diinterpolasi sub-sampel"],
            ["Antarmuka", "Serial USB 115200 baud", "Serial Monitor (angka) dan Serial Plotter (gelombang)"]])
o += NOTE('Cek nomor komponen LED/photodiode yang dibeli dan lengkapi dari datasheet-nya.')
o += H(2, '1.4 Detailed Engineering Design (DED) Rangkaian')
o += H(3, '1.4.1 Tahapan Pengondisi Sinyal')
o += BODY(f'Tahap 1 adalah TIA dengan photodiode tanpa bias (katoda ke masukan inverting, anoda ke VREF) yang mengubah arus foto menjadi tegangan V = VREF + I_pd·R_f1. Kapasitor C_f1 paralel membatasi pita atas dan menjaga kestabilan penguat {C(9)}. Tahap 2 adalah filter lolos-tinggi pasif C_in–R_b yang membuang komponen DC dan sebagian besar fluktuasi napas, diikuti penguat non-inverting dengan R_f2 ∥ C_f2 sebagai filter lolos-rendah. Tahap 3 menggeser sinyal ke titik tengah 1,65 V lewat kapasitor kopling dan pembagi tegangan, dengan dua dioda 1N4148 sebagai pelindung masukan ADC.', first=True)
o += BODY(f'Karena sistem hanya dicatu USB, TL082 diberi catu +5 V dari pin VIN dan sekitar −2 V dari pompa muatan (<i>charge pump</i>) yang digerakkan sinyal PWM 20 kHz dari GPIO25 ESP32. Rentang masukan bersama op-amp JFET tidak mencapai rel negatifnya {C(10)}, sehingga semua titik acuan masukan (anoda photodiode, pin non-inverting tahap 1, R_b, dan R_g) dipindahkan dari ground ke tegangan acuan VREF 1,65 V hasil pembagi 1 kΩ/1 kΩ dari 3,3 V. Dengan cara ini sinyal berayun di sekitar 1,65 V, jauh dari kedua rel catu. Catu total sekitar 7 V berada di bawah kondisi uji datasheet TL082, sehingga konfigurasi ini bersifat eksperimental; tegangan rel diperiksa dengan multimeter sebelum pengukuran.')
o += H(3, '1.4.2 Perhitungan Nilai Komponen')
o += CAP('Tabel 1.2: Perhitungan komponen pengondisi sinyal (per kanal) dan catu')
o += TABLE([["Tahap", "Komponen", "Perhitungan", "Hasil"],
            ["1. TIA", "R_f1 = 100 kΩ, C_f1 = 100 nF", "f_c = 1/(2π·R_f1·C_f1)", "15,9 Hz"],
            ["2. HPF pasif", "C_in = 10 µF, R_b = 100 kΩ", "f_c = 1/(2π·C_in·R_b)", "0,16 Hz"],
            ["2. Penguat", "R_f2 = 100 kΩ, R_g = 1 kΩ", "A = 1 + R_f2/R_g", "101 (40,1 dB)"],
            ["2. LPF", "R_f2 = 100 kΩ, C_f2 = 100 nF", "f_c = 1/(2π·R_f2·C_f2)", "15,9 Hz"],
            ["3. Kopling", "C_c = 10 µF, 100 kΩ ∥ 100 kΩ", "f_c = 1/(2π·C_c·50 kΩ)", "0,32 Hz"],
            ["LED", "R_LED = 220 Ω", "I = (5 − V_F)/R", "≈ 17 mA"],
            ["VREF", "1 kΩ / 1 kΩ dari 3,3 V, 10 µF ∥ 100 nF", "V = 3,3 × 1/(1 + 1)", "1,65 V"],
            ["Charge pump", "C1 = C2 = 10 µF, 2× 1N4148, PWM 20 kHz", "V_NEG ≈ −(3,3 − 2·V_D)", "≈ −2,1 V (tanpa beban)"]])
o += H(3, '1.4.3 Skematik dan Respons Frekuensi')
o += IMG('hardware/schematic/PPG_1kanal_v2c.png', 540)
o += CAP('Gambar 1.2: Skematik satu kanal (CH2 identik, keluaran ke GPIO35)')
o += IMG('hardware/schematic/catu_v2c.png', 470)
o += CAP('Gambar 1.3: Rangkaian catu negatif (charge pump) dan tegangan acuan VREF, dipakai bersama kedua kanal')
o += IMG('report/figures/gbr1_3_bode.png', 430)
o += CAP('Gambar 1.4: Respons frekuensi hasil simulasi fungsi alih, nominal dan 60 variasi toleransi komponen')
o += BODY(f'Simulasi fungsi alih menghasilkan penguatan pita tengah {n(B["gain_mid_db"])} dB (×{n(B["gain_mid"])}) dengan pita −3 dB {n(B["f_low"],2)}–{n(B["f_high"])} Hz, mencakup frekuensi denyut jantung 0,8–3 Hz dan harmonik utamanya. Pemindahan acuan dari ground ke VREF tidak mengubah fungsi alih karena VREF adalah titik AC ground. Pada 1,2 Hz, tunda grup rangkaian sebesar {n(B["gd_1p2_ms"])} ms. Tunda ini identik di kedua kanal bila komponennya sama, tetapi dengan toleransi resistor ±5 %, kapasitor keramik ±10 %, dan elektrolit ±20 %, selisih tunda antarkanal pada 1,2 Hz memiliki simpangan baku {n(B["mismatch_sd_ms"],1)} ms (95 % kasus ≤ {n(B["mismatch_p95_ms"],1)} ms). Karena itu bias antarkanal wajib diukur (uji K3) dan dikoreksi.', first=True)
# ---------------- BAB 2 ----------------
o += H(1, 'BAB 2\nMETODOLOGI')
o += H(2, '2.1 Subjek, Setup, dan Penempatan Sensor')
o += BODY('Pengukuran dilakukan pada satu subjek sehat (anggota kelompok) pada 15 Desember 2026. Sensor dipasang dalam mode transmisif: LED IR di atas kuku menghadap ke bawah dan photodiode di bantalan jari menghadap ke atas, sejajar pada ruas jari terluar. CH1 dipasang di jari telunjuk tangan kanan dan CH2 di ibu jari kaki kanan. Kedua sensor dijepit ringan agar aliran darah tidak terhambat dan ditutup kain hitam untuk menghalangi cahaya ruangan. Subjek duduk tenang dengan tangan dan kaki diam selama perekaman.', first=True)
o += BODY('Panjang lintasan diukur dengan pita ukur pada permukaan tubuh. L_tangan diukur dari takik suprasternal ke bahu, lalu sepanjang lengan hingga ujung jari telunjuk. L_kaki diukur dari takik suprasternal melalui bagian depan tubuh ke lipat paha, lalu sepanjang tungkai hingga ujung ibu jari kaki. Masing-masing diukur tiga kali dan dirata-rata, dan diperoleh ΔL = L_kaki − L_tangan = 60 cm. Nilai ini dimasukkan ke ESP32 dengan perintah L60.')
o += NOTE('Sisipkan foto setup asli (Gambar 2.1): posisi subjek, kedua sensor, breadboard, dan laptop. Sesuaikan posisi subjek bila berbeda.')
o += H(2, '2.2 Akuisisi Data')
o += BODY(f'ESP32 membaca GPIO34 dan GPIO35 (ADC1) dengan resolusi 12 bit dan atenuasi 11 dB {C(11)}. Pencuplikan dijadwalkan setiap 2000 µs (500 Hz) berbasis penghitung micros(). Kedua kanal dibaca berurutan sehingga ada selisih waktu baca puluhan mikrodetik; nilai ini jauh di bawah periode cuplik dan ikut terkoreksi oleh uji K3. Saat program dimulai, ESP32 juga membangkitkan PWM 20 kHz dengan duty cycle 50 % di GPIO25 untuk menggerakkan charge pump catu negatif.', first=True)
o += H(2, '2.3 Ekstraksi Fitur dan Perhitungan TDOA')
o += IMG('report/figures/gbr2_2_algoritma_esp32.png', 540)
o += CAP('Gambar 2.1: Diagram alir algoritma pengolahan sinyal di ESP32')
o += BODY(f'Setiap sampel difilter secara waktu-nyata dengan biquad lolos-tinggi 0,5 Hz dan lolos-rendah 10 Hz. Filter ini kausal sehingga menambah tunda fasa, tetapi koefisiennya sama persis di kedua kanal sehingga tunda tersebut saling meniadakan pada Δt. Kaki gelombang dicari secara <i>streaming</i>: turunan sinyal dibandingkan dengan ambang 0,5 kali turunan maksimum terbaru, dengan masa refrakter 0,33 s dan pemeriksaan amplitudo minimal 0,5 kali amplitudo rata-rata untuk menolak noise. Pada setiap fase naik, titik kemiringan maksimum dicari dalam jendela 250 ms dan lembah sebelumnya dalam jendela 300 ms. Waktu kaki ditentukan dengan metode perpotongan tangen {C(8)}:', first=True)
o += EQ('t_foot = t_maks − (y_maks − y_lembah) / kemiringan_maks          (2.1)')
o += BODY(f'Cara ini memberi estimasi waktu sub-sampel. Tiap kaki CH2 dipasangkan dengan kaki CH1 terdekat yang belum terpakai dalam jendela −50 sampai 400 ms. Lima belas nilai Δt terakhir disimpan; nilai yang menyimpang lebih dari 3 × 1,4826 × MAD dari median dibuang {C(14)}, lalu median sisanya dikurangi bias K3. PWV dihitung dengan Persamaan (1.1), dengan ΔL dalam cm dan Δt dalam ms menjadi PWV = 10·ΔL/Δt (m/s). HR dihitung dari median delapan interval antarkaki CH1 terakhir yang bernilai 0,33–2 s, HR = 60/RR.', first=True)
o += H(2, '2.4 Desain Antarmuka')
o += BODY('Antarmuka memakai Serial Monitor dan Serial Plotter bawaan Arduino IDE pada 115200 baud, sehingga tidak perlu memasang program tambahan di laptop. Dalam mode monitor, setiap denyut yang berhasil dipasangkan menghasilkan satu baris berisi nomor denyut, Δt denyut tersebut, Δt median ± simpangan baku beserta jumlah nilai yang lolos saringan, PWV, dan HR. Dalam mode plotter, sinyal terfilter kedua kanal dikirim pada 100 Hz untuk melihat kualitas gelombang. Nilai ΔL dan bias K3 disimpan di memori flash (NVS) ESP32 sehingga tidak hilang saat alat dimatikan.', first=True)
o += CAP('Tabel 2.1: Perintah papan ketik pada Serial Monitor')
o += TABLE([["Perintah", "Fungsi"],
            ["L60", "Mengisi ΔL = 60 cm (angka bebas, dalam cm)"],
            ["k", "Menjalankan kalibrasi K3 selama 30 s dan menyimpan bias"],
            ["b0", "Mengembalikan bias K3 ke 0"],
            ["p", "Mode plotter (gelombang CH1 dan CH2)"],
            ["m", "Mode monitor (Δt, PWV, HR per denyut)"]])
o += BODY('Contoh satu baris keluaran mode monitor: <i>Denyut 25 | dt sekarang 90,4 ms | dt median 90,8 ± 2,1 ms (14/15) | PWV 6,63 m/s | HR 83 bpm</i>. Program GUI berbasis Python juga dibuat di repositori proyek sebagai alternatif tampilan, tetapi pengukuran pada laporan ini memakai Serial Monitor.')
o += NOTE('Contoh baris di atas ditulis ulang dari format keluaran firmware. Ganti dengan salinan baris asli dari Serial Monitor bila ada.')
o += H(2, '2.5 Prosedur Kalibrasi dan Pengujian')
o += CAP('Tabel 2.2: Daftar uji kalibrasi dan pengujian')
o += TABLE([["Kode", "Uji", "Metode", "Status"],
            ["K1", "ADC → tegangan", "Tegangan DC acuan diukur multimeter", "Tidak dilakukan"],
            ["K2", "Laju cuplik", "Hitung sampel per 60 s", "Tidak dilakukan; laju dijaga timer micros()"],
            ["K3", "Bias antarkanal", "Kedua sensor di dua jari tangan bersebelahan (Δt ≈ 0), 30 s", "Dilakukan, 5 kali"],
            ["K4", "Δt terprogram", "Sinyal sintetis dengan Δt 50–200 ms", "Simulasi algoritma"],
            ["K5", "Jarak ΔL", "Pita ukur, 3 kali per lintasan", "Dilakukan"],
            ["K6", "Repeatability dan respons fisiologis", "10 rekaman istirahat dan 10 rekaman setelah 20 kali squat", "Dilakukan"],
            ["K7", "Ketahanan", "Variasi cahaya, napas, gerak", "Tidak dilakukan"]])
o += BODY('<b>K3.</b> Kedua sensor dipasang pada jari telunjuk dan jari tengah tangan yang sama sehingga gelombang pulsa tiba hampir bersamaan. Perintah k dijalankan dan ESP32 mengumpulkan Δt selama 30 s, lalu menyimpan mediannya sebagai bias. Uji diulang lima kali; bias dari percobaan terakhir yang tersimpan dan dipakai pada pengukuran berikutnya.', first=True)
o += BODY('<b>K6.</b> Setelah K3, sensor CH2 dipindahkan ke ibu jari kaki dan ΔL diisi 60 cm. Pada kondisi istirahat, subjek duduk tenang sekitar 5 menit, lalu dilakukan 10 rekaman. Setiap rekaman dimulai dengan menekan tombol EN agar buffer Δt kosong, menunggu sekitar 30 s, lalu mencatat baris terakhir Serial Monitor (Δt median, SD, PWV, HR). Pada kondisi setelah aktivitas, subjek melakukan 20 kali squat, lalu duduk dan direkam dengan cara yang sama selama fase pemulihan (S1–S10).')
o += NOTE('Sesuaikan detail protokol squat (berapa sesi squat dan jeda antarrekaman) dengan yang benar-benar dilakukan.')
o += BODY(f'Data dianalisis dengan Python (NumPy/SciPy {C(13)}): rata-rata, simpangan baku (SD), koefisien variasi (CV = SD/rata-rata), uji-t Welch untuk membandingkan kondisi istirahat dan setelah squat, serta regresi linear PWV terhadap HR. Uji K4 dilakukan dengan simulasi karena tidak tersedia pembangkit dua pulsa: sinyal PPG sintetis {C(12)} dengan Δt yang diketahui dilewatkan ke model rangkaian dan algoritma.')
# ---------------- BAB 3 ----------------
o += H(1, 'BAB 3\nHASIL DAN PEMBAHASAN')
o += H(2, '3.1 Prosedur Pengoperasian Sistem')
o += LI(['Sambungkan ESP32 ke laptop dengan kabel USB, buka Arduino IDE, unggah sketch pwv_arduino_saja.ino.',
         'Buka Serial Monitor pada 115200 baud dengan akhir baris "New Line". Pastikan tegangan NEG sekitar −2 V dan VREF sekitar 1,65 V.',
         'Kalibrasi bias: pasang kedua sensor di dua jari tangan bersebelahan, ketik k, tunggu 30 s hingga muncul ">> K3 SELESAI".',
         'Pindahkan CH2 ke ibu jari kaki, tutup kedua sensor dengan kain hitam, lalu ketik L60 (ΔL dalam cm).',
         'Subjek duduk diam. Tunggu sekitar 30 s hingga Δt median stabil, lalu baca Δt, PWV, dan HR.',
         'Ketik p dan buka Serial Plotter untuk memeriksa bentuk gelombang bila nilai tidak stabil.'], num=True)
o += H(2, '3.2 Hasil Kalibrasi')
o += H(3, '3.2.1 Bias Antarkanal (K3)')
o += CAP('Tabel 3.1: Hasil uji bias antarkanal K3')
o += TABLE([["Percobaan", "Bias Δt (ms)", "SD dalam 30 s (ms)", "Jumlah pasangan denyut (n)"]] +
           [[r['kode'], n(float(r['dt_ms']), 2), n(float(r['sd_ms']), 2), r['n_k3']] for r in K3['rows']] +
           [["Rata-rata ± SD", f"{n(K3['bias']['mean'],2)} ± {n(K3['bias']['sd'],2)}", n(K3['sd_dalam']['mean'], 2), f"{n(K3['n']['mean'],0)} ± {n(K3['n']['sd'],1)}"]])
o += IMG('report/figures/gbr3_1_k3_bias.png', 330)
o += CAP('Gambar 3.1: Bias Δt pada lima percobaan K3 (batang galat = SD dalam 30 s)')
o += BODY(f'Bias antarkanal rata-rata {n(K3["bias"]["mean"],2)} ± {n(K3["bias"]["sd"],2)} ms. Nilainya kecil dibanding Δt pengukuran (sekitar 90 ms), yaitu kurang dari 1 %, dan jauh di bawah perkiraan selisih tunda grup akibat toleransi komponen pada Subbab 1.4.3. Hal ini terjadi karena posisi kaki gelombang lebih ditentukan oleh komponen frekuensi tinggi fase naik, dan kedua kanal memakai nilai komponen yang sama. Jumlah pasangan denyut {n(K3["n"]["min"],0)}–{n(K3["n"]["max"],0)} dalam 30 s sesuai dengan denyut jantung sekitar 75–80 bpm, sehingga hampir setiap denyut berhasil dideteksi dan dipasangkan. Bias percobaan terakhir ({n(K3["terakhir"],2)} ms) tersimpan di ESP32 dan otomatis dikurangkan pada pengukuran K6.', first=True)
o += BODY('Pada uji awal sebelum pemasangan sensor diperbaiki, K3 menghasilkan bias 200–238 ms dengan SD sekitar 100 ms dan HR terbaca sekitar 150 bpm. Nilai tersebut tidak valid secara fisik untuk dua jari bersebelahan dan menunjukkan noise ikut terdeteksi sebagai denyut. Data tersebut tidak dipakai, bias direset dengan perintah b0, dan K3 diulang setelah sinyal di Serial Plotter tampak teratur.')
o += NOTE('Sesuaikan kalimat "setelah pemasangan sensor diperbaiki" dengan perbaikan yang sebenarnya dilakukan (misalnya posisi LED, penutup cahaya, atau nilai resistor).')
o += H(3, '3.2.2 Panjang Lintasan (K5)')
o += BODY('Panjang lintasan ΔL = 60 cm diperoleh dari rata-rata tiga kali pengukuran L_tangan dan L_kaki. Ketelitian pita ukur dan variasi titik anatomi diperkirakan ±0,5 cm, atau ±0,8 % terhadap ΔL.', first=True)
o += NOTE('Isi nilai L_tangan dan L_kaki tiap ulangan bila tercatat.')
o += H(3, '3.2.3 Verifikasi Algoritma Δt dengan Simulasi (K4)')
o += CAP('Tabel 3.2: Hasil uji Δt terprogram dengan sinyal sintetis (simulasi, 5 ulangan)')
o += TABLE([["Δt acuan (ms)", "Δt terukur rata-rata (ms)", "SD (ms)", "Galat (%)"]] + [[n(r['ref'], 0), n(r['mean'], 2), n(r['sd'], 2), n(r['err'], 2)] for r in K4['rows']])
o += IMG('report/figures/gbr3_2_linearitas_k4.png', 300)
o += CAP('Gambar 3.2: Linearitas pengukuran Δt (simulasi K4)')
o += BODY(f'Pada simulasi, galat Δt di rentang 50–200 ms di bawah 1 % dengan simpangan baku ≤ {n(max(r["sd"] for r in K4["rows"]),1)} ms, kemiringan regresi {n(K4["slope"],4)}, dan R² = {n(K4["r2"],5)}. Hasil ini menunjukkan bahwa metode perpotongan tangen memberi ketelitian lebih baik dari periode cuplik 2 ms. Karena dilakukan dengan sinyal sintetis, hasil K4 hanya memverifikasi algoritma, bukan rangkaian fisik.')
o += H(2, '3.3 Hasil Pengukuran PWV (K6)')
o += CAP('Tabel 3.3: Data pengukuran K6, ΔL = 60 cm')
rows = [["Kode", "Kondisi", "Δt median (ms)", "SD Δt (ms)", "PWV (m/s)", "HR (bpm)"]]
for r in RS['rows'] + SQ['rows']:
    rows.append([r['kode'], r['kondisi'].replace('20x', '20×'), n(float(r['dt_ms']), 1), n(float(r['sd_ms']), 1), n(float(r['pwv_m_s']), 2), r['hr_bpm']])
o += TABLE(rows)
o += CAP('Tabel 3.4: Ringkasan statistik K6 (rata-rata ± SD, n = 10 per kondisi)')
o += TABLE([["Besaran", "Istirahat", "Setelah squat", "Perubahan", "Uji-t Welch"],
            ["Δt (ms)", f"{n(RS['dt_ms']['mean'])} ± {n(RS['dt_ms']['sd'])}", f"{n(SQ['dt_ms']['mean'])} ± {n(SQ['dt_ms']['sd'])}", f"{n(DDT['persen'])} %", f"t = {n(DDT['t'],2)}; p {pv(DDT['p'])}"],
            ["PWV (m/s)", f"{n(RS['pwv_m_s']['mean'],2)} ± {n(RS['pwv_m_s']['sd'],2)}", f"{n(SQ['pwv_m_s']['mean'],2)} ± {n(SQ['pwv_m_s']['sd'],2)}", f"+{n(DPWV['persen'])} %", f"t = {n(DPWV['t'],2)}; p {pv(DPWV['p'])}"],
            ["CV PWV (%)", n(RS['pwv_m_s']['cv']), n(SQ['pwv_m_s']['cv']), "–", "–"],
            ["HR (bpm)", f"{n(RS['hr_bpm']['mean'])} ± {n(RS['hr_bpm']['sd'])}", f"{n(SQ['hr_bpm']['mean'])} ± {n(SQ['hr_bpm']['sd'])}", f"+{n(DHR['persen'])} %", f"t = {n(DHR['t'],2)}; p {pv(DHR['p'])}"],
            ["SD Δt per rekaman (ms)", n(RS['sd_ms']['mean'], 2), n(SQ['sd_ms']['mean'], 2), "–", "–"]])
o += IMG('report/figures/gbr3_2_istirahat_squat.png', 520)
o += CAP('Gambar 3.3: Δt, PWV, dan HR pada kondisi istirahat dan setelah squat (titik = rekaman, kotak = rata-rata ± SD)')
o += BODY(f'Pada kondisi istirahat, PWV jari tangan–kaki sebesar {n(RS["pwv_m_s"]["mean"],2)} ± {n(RS["pwv_m_s"]["sd"],2)} m/s dengan CV {n(RS["pwv_m_s"]["cv"])} %. CV di bawah 5 % menunjukkan pengukuran berulang yang konsisten. Rentang nilai {n(RS["pwv_m_s"]["min"],2)}–{n(RS["pwv_m_s"]["max"],2)} m/s berada dalam orde PWV arteri perifer orang dewasa muda, meskipun tidak dapat dibandingkan langsung dengan nilai acuan PWV karotis–femoralis {C(3)}, {C(4)} karena lintasannya berbeda.', first=True)
o += BODY(f'Setelah 20 kali squat, Δt turun {n(abs(DDT["persen"]))} % sehingga PWV naik {n(DPWV["persen"])} % menjadi {n(SQ["pwv_m_s"]["mean"],2)} ± {n(SQ["pwv_m_s"]["sd"],2)} m/s, sementara HR naik {n(DHR["persen"])} %. Perbedaan kedua kondisi bermakna secara statistik (p {pvh(DPWV["p"])}). Arah perubahan ini sesuai dengan fisiologi: aktivitas fisik menaikkan tekanan darah dan denyut jantung, tekanan transmural yang lebih tinggi membuat dinding arteri bekerja di daerah yang lebih kaku pada kurva tekanan–diameter, sehingga gelombang merambat lebih cepat dan waktu transit pulsa memendek {C(4)}, {C(16)}. SD Δt per rekaman juga lebih besar setelah squat ({n(SQ["sd_ms"]["mean"],2)} ms dibanding {n(RS["sd_ms"]["mean"],2)} ms), konsisten dengan kondisi hemodinamik yang belum stabil.')
o += H(2, '3.4 Hubungan PWV dan Denyut Jantung')
o += IMG('report/figures/gbr3_3_pwv_hr.png', 330)
o += CAP('Gambar 3.4: PWV terhadap HR untuk seluruh 20 rekaman K6')
o += IMG('report/figures/gbr3_4_urutan.png', 480)
o += CAP('Gambar 3.5: PWV dan HR menurut urutan rekaman')
o += BODY(f'Regresi linear seluruh rekaman menghasilkan PWV = {n(REG["slope"],4)}·HR + {n(REG["intercept"],2)} dengan r = {n(REG["r"],3)} (p {pvh(REG["p"])}); artinya PWV naik sekitar {n(REG["slope"]*10,2)} m/s untuk setiap kenaikan HR 10 bpm. Pada rekaman setelah squat, PWV dan HR turun bersamaan selama pemulihan (r = {n(REGS["r"],3)}). Gambar 3.5 memperlihatkan pola pemulihan yang sama pada S1–S5 dan S6–S10: PWV tertinggi tepat setelah squat lalu menurun mendekati nilai istirahat seiring turunnya HR.', first=True)
o += BODY(f'Ketergantungan PWV pada HR merupakan pengganggu (<i>confounder</i>) yang dikenal pada pengukuran kekakuan arteri {C(15)}. Setelah aktivitas, HR naik dan tekanan darah lazimnya ikut naik. Karena tekanan darah tidak diukur, kenaikan PWV dalam data ini tidak dapat dipisahkan antara efek HR dan efek tekanan darah. Konsekuensinya, untuk menilai kekakuan arteri sebagai sifat struktural, PWV harus diukur dalam kondisi istirahat dengan HR yang dilaporkan bersama hasilnya.')
o += H(2, '3.5 Tampilan Antarmuka')
o += NOTE('Sisipkan tangkapan layar Serial Monitor (baris Denyut/PWV/HR) dan Serial Plotter (gelombang CH1 dan CH2) dari video "Serial Monitor" dan "Sinyal Plotter" di folder Drive (Gambar 3.6 dan 3.7), lalu bahas singkat: gelombang teratur sekitar 1 kali per detik, fase naik CH2 tertinggal dari CH1.')
o += H(2, '3.6 Uji Ketahanan (K7)')
o += BODY('Uji ketahanan terhadap variasi cahaya ruangan, napas, dan gerakan tidak dilakukan karena keterbatasan waktu. Pengamatan selama pengembangan menunjukkan bahwa sistem peka terhadap cahaya luar dan pemasangan sensor: tanpa penutup kain hitam atau dengan LED yang tidak sejajar, noise ikut terdeteksi sebagai denyut sehingga HR terbaca terlalu tinggi dan Δt tidak stabil, seperti pada uji K3 awal (Subbab 3.2.1). Penolakan outlier berbasis MAD membantu membuang denyut yang terkena artefak, tetapi tidak dapat memperbaiki sinyal yang didominasi noise. Uji K7 secara kuantitatif disarankan untuk pengembangan berikutnya (Subbab 4.3).', first=True)
# ---------------- BAB 4 ----------------
o += H(1, 'BAB 4\nANALISIS KERJA DAN LIMITASI SISTEM')
o += H(2, '4.1 Analisis Kinerja Sistem')
o += BODY('Ketidakpastian PWV pada satu rekaman diperkirakan dari tiga sumber utama yang saling bebas, digabung dengan akar jumlah kuadrat:', first=True)
o += EQ('u(PWV)/PWV = √[(u(ΔL)/ΔL)² + (u(Δt)/Δt)² + (u(bias)/Δt)²]          (4.1)')
o += CAP('Tabel 4.1: Anggaran ketidakpastian PWV (kondisi istirahat)')
o += TABLE([["Sumber", "Nilai", "Ketidakpastian relatif (%)"],
            ["ΔL (pita ukur, titik anatomi)", "±0,5 cm dari 60 cm", n(u_rel_L, 2)],
            ["Δt median (SD per denyut ≈ " + n(sd_beat, 2) + " ms, 15 nilai)", f"1,253 × SD/√15 ≈ {n(u_dt,2)} ms", n(u_rel_dt, 2)],
            ["Bias K3 (SD antarpercobaan)", f"{n(K3['bias']['sd'],2)} ms", n(u_rel_b, 2)],
            ["Gabungan", f"±{n(u_pwv,2)} m/s", n(u_rel, 2)]])
o += BODY(f'Ketidakpastian instrumen gabungan sekitar {n(u_rel,1)} % (±{n(u_pwv,2)} m/s), lebih kecil dari CV pengukuran berulang saat istirahat ({n(RS["pwv_m_s"]["cv"])} %). Artinya variasi antarrekaman didominasi variasi fisiologis (HR, tekanan darah, napas) dan bukan oleh resolusi alat. Resolusi waktu pencuplikan 2 ms tidak membatasi karena kaki gelombang diinterpolasi sub-sampel (Subbab 3.2.3), dan bias antarkanal yang hanya {n(K3["bias"]["mean"],2)} ms sudah dikoreksi.', first=True)
o += BODY(f'Pemeriksaan konsistensi data menunjukkan bahwa PWV yang tercatat secara sistematis sekitar 0,3 % lebih besar dari 10·ΔL/Δt median yang tercatat, setara dengan ΔL efektif {n(RS["dL_efektif"]["mean"],1)} cm. Selisih ini kemungkinan berasal dari pencatatan Δt dan PWV pada baris Serial Monitor yang berbeda atau dari pembulatan nilai ΔL. Besarnya jauh di bawah ketidakpastian ΔL sehingga tidak memengaruhi kesimpulan, tetapi pencatatan sebaiknya diambil dari baris yang sama.')
o += BODY('Sistem catu tanpa baterai berhasil menjalankan TL082 dari port USB. Konsekuensinya, ayunan keluaran op-amp terbatas pada catu sekitar 7 V dan bergantung pada tegangan USB laptop; bila sinyal terlalu besar, keluaran tahap 1 dapat jenuh di dekat rel +5 V.')
o += H(2, '4.2 Limitasi Sistem')
o += LI(['Pengukuran hanya pada satu subjek, sehingga hasil menunjukkan repeatability dan respons fisiologis, bukan nilai yang dapat digeneralisasi ke populasi.',
         'Tidak ada alat pembanding PWV atau tekanan darah, sehingga akurasi absolut PWV belum tervalidasi dan pengaruh tekanan darah tidak dapat dipisahkan dari pengaruh HR.',
         f'PWV jari tangan–kaki mencakup arteri perifer muskular dan arteriol, sehingga nilainya tidak setara dengan PWV karotis–femoralis acuan klinis {C(1)}, {C(3)}.',
         f'ΔL diukur pada permukaan tubuh sebagai pendekatan panjang lintasan arteri sebenarnya, keterbatasan yang sama dengan metode brakial–pergelangan kaki {C(5)}.',
         'Uji K1, K2, dan K7 tidak dilakukan; K4 hanya diverifikasi dengan simulasi.',
         'Catu TL082 sekitar 7 V berada di bawah kondisi uji datasheet dan bergantung pada tegangan port USB.',
         'Amplitudo PPG di jari kaki kecil dan sangat dipengaruhi suhu serta vasokonstriksi perifer; sensor juga peka terhadap cahaya luar dan pergeseran posisi.',
         'Waktu perekaman setelah squat tidak distandarkan secara ketat sehingga setiap rekaman mewakili tahap pemulihan yang berbeda.'])
o += H(2, '4.3 Saran Pengembangan')
o += LI(['Mengukur lebih banyak subjek dengan variasi usia untuk melihat hubungan PWV dengan usia.',
         'Menambahkan pengukuran tekanan darah dan membandingkan dengan alat PWV komersial untuk validasi akurasi.',
         'Melakukan uji ketahanan K7 secara kuantitatif: variasi cahaya ruangan, napas dalam, dan gerakan kecil.',
         'Memakai op-amp rail-to-rail bercatu tunggal 5 V atau konverter DC-DC isolasi agar catu tidak lagi eksperimental.',
         'Memakai kapasitor film toleransi 1–5 % dan komponen berpasangan agar tunda kedua kanal identik.',
         'Menambahkan EKG sebagai acuan waktu jantung untuk mengukur pulse transit time masing-masing lintasan.'])
# ---------------- PENUTUP ----------------
o += H(1, 'LINK VIDEO DEMO DAN KODE')
o += P('Video demo (setup hingga tampilan): [tempel link Google Drive, akses "Siapa saja yang memiliki link"]', align='left', sa=6)
o += P('Kode firmware dan analisis: https://github.com/raaahl15/PWV-Kelompok12 (firmware/pwv_arduino_saja, software/processing).', align='left', sa=6)
o += H(1, 'DAFTAR PUSTAKA')
refs = [
 'S. Laurent et al., "Expert consensus document on arterial stiffness: methodological issues and clinical applications," <i>Eur. Heart J.</i>, vol. 27, no. 21, pp. 2588–2605, 2006.',
 'C. Vlachopoulos, K. Aznaouridis, and C. Stefanadis, "Prediction of cardiovascular events and all-cause mortality with arterial stiffness: a systematic review and meta-analysis," <i>J. Am. Coll. Cardiol.</i>, vol. 55, no. 13, pp. 1318–1327, 2010.',
 'L. M. Van Bortel et al., "Expert consensus document on the measurement of aortic stiffness in daily practice using carotid-femoral pulse wave velocity," <i>J. Hypertens.</i>, vol. 30, no. 3, pp. 445–448, 2012.',
 'The Reference Values for Arterial Stiffness\' Collaboration, "Determinants of pulse wave velocity in healthy people and in the presence of cardiovascular risk factors: \'establishing normal and reference values\'," <i>Eur. Heart J.</i>, vol. 31, no. 19, pp. 2338–2350, 2010.',
 'A. Yamashina et al., "Validity, reproducibility, and clinical significance of noninvasive brachial-ankle pulse wave velocity measurement," <i>Hypertens. Res.</i>, vol. 25, no. 3, pp. 359–364, 2002.',
 'J. Allen, "Photoplethysmography and its application in clinical physiological measurement," <i>Physiol. Meas.</i>, vol. 28, no. 3, pp. R1–R39, 2007.',
 'M. Elgendi, "On the analysis of fingertip photoplethysmogram signals," <i>Curr. Cardiol. Rev.</i>, vol. 8, no. 1, pp. 14–25, 2012.',
 'Y. C. Chiu, P. W. Arand, S. G. Shroff, T. Feldman, and J. D. Carroll, "Determination of pulse wave velocities with computerized algorithms," <i>Am. Heart J.</i>, vol. 121, no. 5, pp. 1460–1470, 1991.',
 'J. G. Webster, Ed., <i>Medical Instrumentation: Application and Design</i>, 4th ed. Hoboken, NJ, USA: Wiley, 2010.',
 'Texas Instruments, "TL08xx JFET-input operational amplifiers," datasheet SLOS081. [Online]. Tersedia: https://www.ti.com/lit/ds/symlink/tl082.pdf',
 'Espressif Systems, "ESP32 series datasheet." [Online]. Tersedia: https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf',
 'S. C. Millasseau, J. M. Ritter, K. Takazawa, and P. J. Chowienczyk, "Contour analysis of the photoplethysmographic pulse measured at the finger," <i>J. Hypertens.</i>, vol. 24, no. 8, pp. 1449–1456, 2006.',
 'P. Virtanen et al., "SciPy 1.0: fundamental algorithms for scientific computing in Python," <i>Nat. Methods</i>, vol. 17, pp. 261–272, 2020.',
 'C. Leys, C. Ley, O. Klein, P. Bernard, and L. Licata, "Detecting outliers: Do not use standard deviation around the mean, use absolute deviation around the median," <i>J. Exp. Soc. Psychol.</i>, vol. 49, no. 4, pp. 764–766, 2013.',
 'F. Lantelme, P.-Y. Mestre-Lepage, C. Mestre, J. A. Topouchian, and M. E. Safar, "Heart rate: an important confounder of pulse wave velocity assessment," <i>Hypertension</i>, vol. 39, no. 6, pp. 1083–1087, 2002.',
 'R. Mukkamala et al., "Toward ubiquitous blood pressure monitoring via pulse transit time: theory and practice," <i>IEEE Trans. Biomed. Eng.</i>, vol. 62, no. 8, pp. 1879–1901, 2015.',
]
for k, r in enumerate(refs): o += P(f'[{k+1}] ' + r, align='left', fi=-24, ind=24, sb=3, raw=True)
o += H(1, 'LAMPIRAN')
o += P('Lampiran A. Data mentah K3 dan K6: data/processed/pengukuran_1subjek_2026-12-15.csv di repositori proyek.', align='left', sa=4)
o += P('Lampiran B. Skrip analisis statistik dan gambar Bab 3: software/processing/analisis_pengukuran.py.', align='left', sa=4)
o += P('Lampiran C. Langkah perakitan rangkaian: hardware/LANGKAH_PERAKITAN_v2c_USB_TL082_pump.md.', align='left', sa=4)
o += '</body></html>'
open('report/Laporan_Akhir.html', 'w').write(o)
print(len(o))
