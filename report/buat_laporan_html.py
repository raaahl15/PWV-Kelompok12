"""Membangun HTML laporan (draf berbasis simulasi) untuk diimpor ke Google Docs.
Jalankan dari root repo: python3 report/buat_laporan_html.py"""
import html, json, base64
R = json.load(open('data/simulasi/hasil_simulasi.json'))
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
B, K3, K4, K6, K7 = R['bode'], R['K3'], R['K4'], R['K6'], R['K7']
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
            ["1", "Amanda Syahla Audreya", "23/513483/TK/56423", "Perangkat keras dan optik", "Rangkaian PPG 2 kanal, penempatan sensor, klip dan pelindung cahaya; Bab 1.3–1.4, 2.1"],
            ["2", "Rahul Ghulam Hidayatulloh (Ketua)", "23/519760/TK/57266", "Firmware, algoritma, integrasi", "Akuisisi ESP32, algoritma foot/Δt/PWV, simulasi sistem, koordinasi; Bab 2.2–2.3, Bab 4"],
            ["3", "Hanna Priscylla Adoe", "23/520117/TK/57319", "GUI, kalibrasi, dokumentasi", "GUI Python, uji kalibrasi dan statistik, video demo, penyuntingan laporan; Bab 2.4–2.5, Bab 3"]])
o += NOTE('Sesuaikan kolom tugas dengan kontribusi akhir.')
o += H(1, 'DAFTAR ISI')
o += P('[Sisipkan daftar isi otomatis: menu Sisipkan → Daftar isi.]', size=10, i=True, align='left', ls=100)
# ---------------- BAB 1 ----------------
o += H(1, 'BAB 1\nDESKRIPSI SISTEM DAN DASAR PERANCANGAN')
o += H(2, '1.1 Latar Belakang dan Prinsip Pengukuran PWV')
o += BODY(f'Kekakuan arteri meningkat seiring usia, hipertensi, dan diabetes, dan merupakan prediktor independen kejadian kardiovaskular serta mortalitas {C(1)}, {C(2)}. Indikator kekakuan arteri yang paling banyak dipakai adalah kecepatan gelombang pulsa (<i>pulse wave velocity</i>, PWV): makin kaku dinding arteri, makin cepat gelombang tekanan merambat. Standar acuan klinis adalah PWV karotis–femoralis {C(3)}, dengan nilai normal yang bergantung pada usia dan tekanan darah {C(4)}. Karena pengukuran karotis–femoralis memerlukan tonometri dan operator terlatih, dikembangkan metode perifer yang lebih praktis, misalnya PWV brakial–pergelangan kaki {C(5)}.', first=True)
o += BODY(f'Sistem ini mengukur PWV perifer dua titik memakai fotopletismografi (PPG), yaitu deteksi perubahan volume darah mikrovaskular secara optik {C(6)}, {C(7)}. Dua sensor PPG dipasang di jari tangan (CH1) dan jari kaki (CH2). Gelombang pulsa dari jantung tiba lebih dulu di jari tangan karena lintasannya lebih pendek. PWV dihitung dari selisih panjang lintasan dan selisih waktu tiba (<i>time difference of arrival</i>, TDOA):')
o += EQ('PWV = ΔL / Δt = (L_kaki − L_tangan) / (t_foot,CH2 − t_foot,CH1)          (1.1)')
o += BODY('dengan L_kaki dan L_tangan jarak permukaan tubuh dari takik suprasternal ke titik sensor (m), dan t_foot waktu kaki (<i>foot</i>) gelombang di tiap kanal (s). Kaki gelombang dipakai sebagai titik acuan karena relatif tidak terpengaruh pantulan gelombang {C(8)}.', first=True)
o += H(2, '1.2 Blok Diagram Sistem')
o += IMG('report/figures/gbr1_1_blok_diagram.png', 520)
o += CAP('Gambar 1.1: Blok diagram sistem pengukur PWV 2 titik')
o += BODY('Setiap kanal terdiri dari LED inframerah dan photodiode, penguat transimpedansi (TIA), filter band-pass aktif, dan penggeser level ke rentang ADC. Kedua kanal dibuat identik agar tunda (<i>delay</i>) rangkaian sama dan saling meniadakan pada Δt. ESP32 mencuplik kedua kanal pada 500 Hz dan mengirim data ke laptop lewat USB. Program Python memfilter sinyal, mendeteksi kaki gelombang, menghitung Δt, lalu menampilkan PWV dari jarak ΔL yang dimasukkan lewat papan ketik.', first=True)
o += H(2, '1.3 Spesifikasi Sensor')
o += CAP('Tabel 1.1: Spesifikasi sensor dan sistem akuisisi')
o += TABLE([["Parameter", "Nilai", "Keterangan"],
            ["Sumber cahaya", "LED IR 5 mm, 940 nm", "Penetrasi jaringan lebih dalam dari cahaya tampak [6]"],
            ["Detektor", "Photodiode 5 mm peka IR", "Mode fotovoltaik (tanpa bias), noise rendah"],
            ["Konfigurasi", "Transmisif (LED di kuku, PD di bantalan jari)", "Sinyal AC lebih besar dari mode reflektif"],
            ["Arus LED", "≈ 20 mA", "(9 − 1,3) V / 390 Ω"],
            ["ADC", "ESP32 ADC1, 12 bit, atenuasi 11 dB", "Rentang ≈ 0–3,1 V; GPIO34 (CH1), GPIO35 (CH2) [11]"],
            ["Laju cuplik", "500 Hz per kanal", "Resolusi waktu 2 ms; foot diinterpolasi sub-sampel"],
            ["Catu analog", "±9 V (2 baterai 9 V)", "Memenuhi rentang catu TL082 [10]"]])
o += NOTE('Cek nomor komponen LED/photodiode yang dibeli dan lengkapi dari datasheet-nya.')
o += H(2, '1.4 Detailed Engineering Design (DED) Rangkaian')
o += H(3, '1.4.1 Tahapan Pengondisi Sinyal')
o += BODY(f'Tahap 1 adalah TIA dengan photodiode tanpa bias (katoda ke masukan inverting) yang mengubah arus foto menjadi tegangan V = I_pd·R_f1. Kapasitor C_f1 paralel membatasi pita atas dan menjaga kestabilan penguat {C(9)}. Tahap 2 adalah filter lolos-tinggi pasif C_in–R_b yang membuang komponen DC dan sebagian besar fluktuasi napas, diikuti penguat non-inverting dengan R_f2 ∥ C_f2 sebagai filter lolos-rendah. Tahap 3 menggeser sinyal ke titik tengah 1,65 V lewat kapasitor kopling dan pembagi tegangan, dengan dua dioda 1N4148 sebagai pelindung masukan ADC. Topologi non-inverting dipilih agar frekuensi potong bawah tetap rendah memakai kapasitor 10 µF yang tersedia.', first=True)
o += H(3, '1.4.2 Perhitungan Nilai Komponen')
o += CAP('Tabel 1.2: Perhitungan komponen pengondisi sinyal (per kanal)')
o += TABLE([["Tahap", "Komponen", "Perhitungan", "Hasil"],
            ["1. TIA", "R_f1 = 100 kΩ, C_f1 = 100 nF", "f_c = 1/(2π·R_f1·C_f1)", "15,9 Hz"],
            ["2. HPF pasif", "C_in = 10 µF, R_b = 100 kΩ", "f_c = 1/(2π·C_in·R_b)", "0,16 Hz"],
            ["2. Penguat", "R_f2 = 100 kΩ, R_g = 1 kΩ", "A = 1 + R_f2/R_g", "101 (40,1 dB)"],
            ["2. LPF", "R_f2 = 100 kΩ, C_f2 = 100 nF", "f_c = 1/(2π·R_f2·C_f2)", "15,9 Hz"],
            ["3. Kopling", "C_c = 10 µF, 100 kΩ ∥ 100 kΩ", "f_c = 1/(2π·C_c·50 kΩ)", "0,32 Hz"],
            ["LED", "R_LED = 390 Ω", "I = (9 − V_F)/R", "≈ 20 mA"]])
o += H(3, '1.4.3 Skematik dan Respons Frekuensi')
o += IMG('hardware/schematic/PPG_1kanal_v1_1.png', 520)
o += CAP('Gambar 1.2: Skematik satu kanal (CH2 identik, keluaran ke GPIO35)')
o += IMG('report/figures/gbr1_3_bode.png', 430)
o += CAP('Gambar 1.3: Respons frekuensi hasil simulasi, nominal dan 60 variasi toleransi komponen')
o += BODY(f'Simulasi fungsi alih menghasilkan penguatan pita tengah {n(B["gain_mid_db"])} dB (×{n(B["gain_mid"])}) dengan pita −3 dB {n(B["f_low"],2)}–{n(B["f_high"])} Hz, mencakup frekuensi denyut jantung 0,8–3 Hz dan harmonik utamanya. Pada 1,2 Hz, tunda grup rangkaian sebesar {n(B["gd_1p2_ms"])} ms. Tunda ini identik di kedua kanal bila komponennya sama, tetapi dengan toleransi resistor ±5 %, kapasitor keramik ±10 %, dan elektrolit ±20 %, selisih tunda antarkanal pada 1,2 Hz memiliki simpangan baku {n(B["mismatch_sd_ms"],1)} ms (95 % kasus ≤ {n(B["mismatch_p95_ms"],1)} ms). Karena itu bias antarkanal wajib diukur (uji K3) dan dikoreksi.', first=True)
# ---------------- BAB 2 ----------------
o += H(1, 'BAB 2\nMETODOLOGI')
o += H(2, '2.1 Setup dan Penempatan Sensor')
o += IMG('report/figures/gbr2_1_susunan.png', 470)
o += CAP('Gambar 2.1: Ilustrasi susunan pengukuran')
o += BODY('Subjek berbaring terlentang dan beristirahat 5 menit sebelum pengukuran agar tekanan darah dan denyut stabil. Sensor CH1 dijepit di jari telunjuk tangan kanan dan CH2 di ibu jari kaki kanan, masing-masing ditutup kain hitam untuk menghalangi cahaya ruangan. L_tangan dan L_kaki diukur dengan pita ukur dari takik suprasternal ke titik sensor sebanyak tiga kali, lalu ΔL dihitung dari rata-ratanya. Laptop dijalankan dengan baterai (charger dicabut) agar interferensi jala-jala 50 Hz berkurang.', first=True)
o += NOTE('Ganti Gambar 2.1 dengan foto setup asli.')
o += H(2, '2.2 Akuisisi Data')
o += BODY(f'ESP32 membaca GPIO34 dan GPIO35 (ADC1) dengan resolusi 12 bit dan atenuasi 11 dB {C(11)}. Pencuplikan dijadwalkan setiap 2000 µs (500 Hz) berbasis penghitung micros(), lalu nilai kedua kanal dikirim lewat serial 115200 baud. Kedua kanal dibaca berurutan sehingga ada selisih waktu baca puluhan mikrodetik; nilai ini jauh di bawah periode cuplik dan ikut terkoreksi oleh uji K3.', first=True)
o += H(2, '2.3 Ekstraksi Fitur dan Perhitungan TDOA')
o += IMG('report/figures/gbr2_2_algoritma.png', 520)
o += CAP('Gambar 2.2: Diagram alir algoritma pengolahan sinyal')
o += BODY(f'Sinyal tiap kanal difilter Butterworth band-pass orde 2 (0,5–10 Hz) secara maju-mundur (<i>zero-phase</i>) sehingga filter digital tidak menambah tunda {C(13)}. Setelah dinormalisasi, puncak sistolik dideteksi dengan jarak minimum 0,33 s. Kaki gelombang ditentukan dengan metode perpotongan tangen {C(8)}: garis singgung di titik kemiringan maksimum fase naik dipotongkan dengan garis horizontal melalui lembah sebelumnya. Cara ini memberi estimasi waktu sub-sampel. Tiap kaki CH1 dipasangkan dengan kaki CH2 pertama dalam jendela 0–400 ms. Nilai Δt per denyut yang menyimpang lebih dari 3 kali deviasi absolut median (MAD) dibuang {C(14)}. Median Δt dikurangi bias K3, lalu PWV dihitung dengan Persamaan (1.1). Denyut jantung (HR) dihitung dari median interval antarpuncak CH1.', first=True)
o += H(2, '2.4 Desain Antarmuka (GUI)')
o += BODY('GUI Python membaca data serial secara waktu-nyata dan menampilkan: (1) grafik gelombang CH1 dan CH2 dengan penanda kaki gelombang, (2) kolom masukan ΔL dalam cm lewat papan ketik, (3) nilai Δt (ms), PWV (m/s), dan HR (bpm) yang diperbarui setiap 10 s dari jendela 30 s, serta (4) tombol simpan data mentah ke CSV untuk analisis ulang.', first=True)
o += H(2, '2.5 Prosedur Kalibrasi, Pengujian, dan Simulasi')
o += CAP('Tabel 2.1: Daftar uji kalibrasi dan pengujian')
o += TABLE([["Kode", "Uji", "Metode", "Keluaran"],
            ["K1", "ADC → tegangan", "Tegangan DC acuan diukur multimeter", "Persamaan konversi, galat"],
            ["K2", "Laju cuplik", "Hitung sampel per 60 s", "f_s aktual"],
            ["K3", "Bias antarkanal", "Sinyal sama ke CH1 dan CH2 (Δt = 0)", "Bias Δt sistem"],
            ["K4", "Δt terprogram", "Sumber 2 pulsa, Δt 50–200 ms, 5 ulangan", "Galat, linearitas"],
            ["K5", "Jarak ΔL", "Pengukuran pita ukur 3 kali", "Rata-rata ± SD ΔL"],
            ["K6", "Repeatability subjek", "3 subjek × 5 pengukuran × 30 s", "Rata-rata, SD, CV PWV"],
            ["K7", "Ketahanan", "Variasi noise, napas, 50 Hz, gerak", "Perubahan PWV (%)"]])
o += BODY(f'Sebelum data laboratorium tersedia, seluruh rantai sistem diverifikasi dengan simulasi Python (NumPy/SciPy {C(13)}). Sinyal PPG sintetis dibangkitkan dari dua komponen Gaussian (sistolik dan diastolik) {C(12)} dengan variabilitas denyut 3 %, fluktuasi napas 0,25 Hz, interferensi 50 Hz, dan noise putih (SNR 30 dB). Gelombang jari kaki dibuat lebih landai dengan filter lolos-rendah τ = 12 ms untuk meniru redaman arteri perifer. Sinyal dilewatkan ke model rangkaian dengan toleransi komponen acak, dicuplik 500 Hz, dikuantisasi 12 bit, lalu diolah dengan algoritma pada Gambar 2.2. Uji K1, K2, dan K5 bersifat fisik sehingga hanya dapat dilakukan di laboratorium.')
# ---------------- BAB 3 ----------------
o += H(1, 'BAB 3\nHASIL DAN PEMBAHASAN')
o += NOTE('SEMUA ANGKA DI BAB 3 ADALAH HASIL SIMULASI. Ganti dengan data pengukuran laboratorium sebelum dikumpulkan, atau tulis jelas sebagai hasil simulasi.')
o += H(2, '3.1 Prosedur Pengoperasian Sistem')
o += LI(['Pasang baterai ±9 V, sambungkan ESP32 ke laptop, lalu jalankan GUI.', 'Pasang klip CH1 di jari tangan dan CH2 di jari kaki, tutup dengan kain hitam.', 'Ukur L_tangan dan L_kaki, masukkan ΔL (cm) di GUI.', 'Tunggu ±5 s hingga sinyal stabil, rekam 30 s dengan subjek diam.', 'Baca Δt, PWV, dan HR; simpan data CSV.'], num=True)
o += H(2, '3.2 Hasil Kalibrasi')
o += BODY(f'<b>K1, K2, dan K5</b> menunggu pengukuran laboratorium. <b>K3 (bias antarkanal):</b> pada satu set komponen acak, bias terukur {n(K3["dev_mean_ms"],2)} ± {n(K3["dev_sd_ms"],2)} ms (n = {K3["dev_n"]}); antar-20 set komponen berbeda simpangan bakunya {n(K3["mc_sd_ms"],2)} ms. Bias ini disimpan dan dikurangkan pada semua pengukuran berikutnya. Nilai ini lebih kecil dari selisih tunda grup pada 1,2 Hz (Subbab 1.4.3) karena posisi kaki gelombang lebih ditentukan oleh komponen frekuensi tinggi fase naik.', first=True)
o += CAP('Tabel 3.1: Hasil uji Δt terprogram, K4 (simulasi, 5 ulangan)')
o += TABLE([["Δt acuan (ms)", "Δt terukur rata-rata (ms)", "SD (ms)", "Galat (%)"]] + [[n(r['ref'], 0), n(r['mean'], 2), n(r['sd'], 2), n(r['err'], 2)] for r in K4['rows']])
o += IMG('report/figures/gbr3_2_linearitas_k4.png', 300)
o += CAP('Gambar 3.1: Linearitas pengukuran Δt (simulasi K4)')
o += BODY(f'Pada rentang 50–200 ms, galat Δt di bawah 1 % dengan simpangan baku ≤ {n(max(r["sd"] for r in K4["rows"]),1)} ms, kemiringan regresi {n(K4["slope"],4)}, dan R² = {n(K4["r2"],5)}. Resolusi sub-sampel metode perpotongan tangen membuat ketelitian Δt lebih baik dari periode cuplik 2 ms.')
o += H(2, '3.3 Hasil Pengukuran PWV pada Subjek')
o += IMG('report/figures/gbr3_1_sinyal_simulasi.png', 470)
o += CAP('Gambar 3.2: (a) Keluaran ADC kedua kanal dan (b) sinyal terfilter dengan kaki gelombang (simulasi S1)')
o += CAP('Tabel 3.2: Hasil pengukuran PWV, K6 (subjek virtual, 5 pengukuran × 30 s)')
o += TABLE([["Subjek", "ΔL (cm)", "PWV acuan model (m/s)", "Δt (ms)", "PWV terukur (m/s)", "CV (%)", "Galat (%)", "HR (bpm)"]] +
           [[r['subj'], n(r['dL_cm'], 0), n(r['pwv_true'], 1), f'{n(r["dt_mean"])} ± {n(r["dt_sd"])}', f'{n(r["pwv_mean"],2)} ± {n(r["pwv_sd"],2)}', n(r['cv']), n(r['err']), n(r['hr'], 0)] for r in K6])
cvmax = max(r['cv'] for r in K6); errs = [r['err'] for r in K6]
o += BODY(f'Pengulangan pengukuran sangat konsisten (CV ≤ {n(cvmax)} %), tetapi PWV terukur secara sistematis {n(min(errs))} sampai {n(max(errs))} % lebih rendah dari nilai acuan model. Penyebabnya adalah perbedaan bentuk gelombang: fase naik gelombang jari kaki yang lebih landai menggeser perpotongan tangen ke belakang sehingga Δt bertambah ±10 ms. Hasil ini menunjukkan bahwa uji K3 dan K4 (bentuk gelombang sama di kedua kanal) belum cukup untuk menjamin akurasi PWV; bias akibat bentuk gelombang perlu dibandingkan dengan alat acuan. Nilai CV pada subjek nyata diperkirakan lebih besar karena variasi fisiologis dan artefak yang tidak sepenuhnya dimodelkan.', first=True)
o += H(2, '3.4 Uji Ketahanan terhadap Gangguan')
o += CAP('Tabel 3.3: Hasil uji ketahanan, K7 (simulasi S1, 5 ulangan)')
o += TABLE([["Kondisi", "PWV (m/s)", "SD (m/s)", "Perubahan (%)"]] + [[r['kondisi'], n(r['pwv'], 2), n(r['sd'], 2), n(r['delta'])] for r in K7])
o += BODY(f'Perubahan PWV pada semua kondisi gangguan tetap di bawah {n(max(abs(r["delta"]) for r in K7)+0.05,0) if max(abs(r["delta"]) for r in K7) >= 1 else "1"} %. Filter band-pass zero-phase meredam noise putih, fluktuasi napas, dan interferensi 50 Hz, sedangkan penolakan outlier berbasis MAD membuang denyut yang terkena artefak gerak. Di laboratorium, uji ini dilakukan dengan menggeser posisi klip dan menyalakan atau mematikan lampu ruangan.', first=True)
o += H(2, '3.5 Tampilan Antarmuka')
o += NOTE('Sisipkan tangkapan layar GUI saat pengukuran (Gambar 3.3) dan bahas singkat.')
# ---------------- BAB 4 ----------------
o += H(1, 'BAB 4\nANALISIS KERJA DAN LIMITASI SISTEM')
o += H(2, '4.1 Analisis Kinerja Sistem')
o += BODY(f'Berdasarkan simulasi, rantai pengukuran Δt mencapai galat di bawah 1 % dengan presisi sub-milidetik pada bentuk gelombang yang sama, sehingga resolusi pencuplikan 500 Hz bukan faktor pembatas. Sumber galat dominan berturut-turut adalah: (1) perbedaan bentuk gelombang tangan dan kaki, yang dalam model menghasilkan bias PWV sekitar −12 %; (2) ketidakcocokan komponen analog antarkanal, hingga ±{n(B["mismatch_p95_ms"],0)} ms bila tidak dikalibrasi; (3) ketidakpastian ΔL, ±0,5 cm atau ±0,8 % pada ΔL = 60 cm; dan (4) artefak gerak. Galat (2) dihilangkan dengan kalibrasi K3 per alat, sedangkan galat (1) memerlukan perbandingan dengan alat acuan.', first=True)
o += H(2, '4.2 Limitasi Sistem')
o += LI(['Seluruh hasil pada laporan ini masih berupa simulasi; kinerja nyata harus dikonfirmasi dengan data laboratorium.',
         f'PWV jari tangan–kaki mencakup arteri perifer muskular sehingga nilainya tidak setara dengan PWV karotis–femoralis acuan klinis {C(1)}, {C(3)}.',
         f'ΔL diukur pada permukaan tubuh sebagai pendekatan panjang lintasan arteri sebenarnya, keterbatasan yang sama dengan metode brakial–pergelangan kaki {C(5)}.',
         'Amplitudo PPG di jari kaki kecil dan sangat dipengaruhi suhu serta vasokonstriksi perifer.',
         'Tidak ada alat pembanding komersial untuk validasi akurasi absolut.'])
o += H(2, '4.3 Saran Pengembangan')
o += LI(['Memakai kapasitor film toleransi 1–5 % dan komponen berpasangan agar tunda kedua kanal identik.',
         'Memvalidasi terhadap alat PWV atau oksimeter acuan dan menurunkan faktor koreksi bias bentuk gelombang.',
         'Menambahkan EKG sebagai acuan waktu (pulse transit time) dan pengukuran di lebih banyak titik.'])
# ---------------- PENUTUP ----------------
o += H(1, 'LINK VIDEO DEMO')
o += P('Video demo (setup hingga tampilan): [tempel link Google Drive, akses "Siapa saja yang memiliki link"]', align='left', sa=6)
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
]
for k, r in enumerate(refs): o += P(f'[{k+1}] ' + r, align='left', fi=-24, ind=24, sb=3, raw=True)
o += '</body></html>'
open('report/Laporan_draf_simulasi.html', 'w').write(o)
print(len(o))
