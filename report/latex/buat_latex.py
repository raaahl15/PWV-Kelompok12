"""Membangun sumber LaTeX laporan akhir (kelas skripsidtntf, template DTNTF FT UGM).
Teks dan angka sama dengan report/buat_laporan_akhir.py (versi Google Docs).
Jalankan dari root repo:  python3 report/latex/buat_latex.py
Lalu compile:             cd report/latex && latexmk -pdf laporan_akhir.tex
"""
import json, csv, os

OUT = 'report/latex'
R = json.load(open('data/simulasi/hasil_simulasi.json'))
D = json.load(open('data/processed/hasil_pengukuran.json'))
B, K4 = R['bode'], R['K4']
K3, RS, SQ = D['k3'], D['istirahat'], D['squat']
DPWV, DDT, DHR, REG, REGS = D['beda_pwv_m_s'], D['beda_dt_ms'], D['beda_hr_bpm'], D['pwv_vs_hr'], D['pwv_vs_hr_squat']
DL = 60.0

# Link video demo: ganti di sini saja bila link berubah, lalu jalankan ulang skrip.
LINK_VIDEO = 'https://drive.google.com/drive/folders/1aByyGZ1fSpVDOs0jPUyjfgQ7RwwPML6H'
LINK_KODE = 'https://github.com/raaahl15/PWV-Kelompok12'


def n(x, d=1):
    return f"{x:.{d}f}".replace('.', '{,}').replace('-', '$-$')


def pv(p):
    return '$<$ 0{,}001' if p < 0.001 else n(p, 3)


sd_beat = RS['sd_ms']['mean']; u_dt = 1.253 * sd_beat / 15 ** 0.5
u_rel_dt = 100 * u_dt / RS['dt_ms']['mean']; u_rel_L = 100 * 0.5 / DL; u_rel_b = 100 * K3['bias']['sd'] / RS['dt_ms']['mean']
u_rel = (u_rel_dt ** 2 + u_rel_L ** 2 + u_rel_b ** 2) ** 0.5; u_pwv = RS['pwv_m_s']['mean'] * u_rel / 100


def fig(path, w, cap, lab, short=None, pos='htbp'):
    sc = f'[{short}]' if short else ''
    return (f"\\begin{{figure}}[{pos}]\n\\centering\n\\includegraphics[width={w}\\textwidth]{{{path}}}\n"
            f"\\caption{sc}{{{cap}}}\n\\label{{{lab}}}\n\\end{{figure}}\n\n")


def table(cap, lab, spec, rows, size='\\small', pos='htbp'):
    o = f"\\begin{{table}}[{pos}]\n\\centering\n\\caption{{{cap}}}\n\\label{{{lab}}}\n{size}\n"
    spec = spec.replace('p{', 'P{').replace('X', 'Y')
    o += f"\\begin{{tabularx}}{{\\textwidth}}{{{spec}}}\n\\hline\n"
    o += ' & '.join(f"\\textbf{{{c}}}" for c in rows[0]) + ' \\\\\n\\hline\n'
    for r in rows[1:]:
        o += ' & '.join(str(c) for c in r) + ' \\\\\n\\hline\n'
    return o + "\\end{tabularx}\n\\end{table}\n\n"


def catatan(t):
    """Catatan untuk penyusun: hanya tampil bila \\tampilkancatatantrue di laporan_akhir.tex."""
    return f"\\catatan{{{t}}}\n\n"


# ======================================================= BAB I
b1 = r"""\chapter{DESKRIPSI SISTEM DAN DASAR PERANCANGAN}\label{bab:sistem}
\section{Latar Belakang dan Prinsip Pengukuran PWV}\label{sec:prinsip}

Kekakuan arteri meningkat seiring usia, hipertensi, dan diabetes, dan merupakan prediktor independen kejadian kardiovaskular serta mortalitas \cite{laurent2006,vlachopoulos2010}. Indikator kekakuan arteri yang paling banyak dipakai adalah kecepatan gelombang pulsa (\textit{pulse wave velocity}, PWV): makin kaku dinding arteri, makin cepat gelombang tekanan merambat. Standar acuan klinis adalah PWV karotis--femoralis \cite{vanbortel2012}, dengan nilai normal yang bergantung pada usia dan tekanan darah \cite{rvasc2010}. Karena pengukuran karotis--femoralis memerlukan tonometri dan operator terlatih, dikembangkan metode perifer yang lebih praktis, misalnya PWV brakial--pergelangan kaki \cite{yamashina2002}.

Sistem ini mengukur PWV perifer dua titik memakai fotopletismografi (PPG), yaitu deteksi perubahan volume darah mikrovaskular secara optik \cite{allen2007,elgendi2012}. Dua sensor PPG dipasang di jari telunjuk tangan (CH1) dan ibu jari kaki (CH2). Gelombang pulsa dari jantung tiba lebih dulu di jari tangan karena lintasannya lebih pendek. PWV dihitung dari selisih panjang lintasan dan selisih waktu tiba (\textit{time difference of arrival}, TDOA):
\begin{equation}
\mathrm{PWV} = \frac{\Delta L}{\Delta t} = \frac{L_\mathrm{kaki} - L_\mathrm{tangan}}{t_\mathrm{foot,CH2} - t_\mathrm{foot,CH1}}
\label{eq:pwv}
\end{equation}
dengan $L_\mathrm{kaki}$ dan $L_\mathrm{tangan}$ jarak permukaan tubuh dari takik suprasternal ke titik sensor (m), dan $t_\mathrm{foot}$ waktu kaki (\textit{foot}) gelombang di tiap kanal (s). Kaki gelombang dipakai sebagai titik acuan karena relatif tidak terpengaruh pantulan gelombang \cite{chiu1991}. Karena kecepatan gelombang juga bergantung pada tekanan darah dan denyut jantung \cite{rvasc2010,lantelme2002}, sistem ini sekaligus menampilkan denyut jantung (HR).

\section{Blok Diagram Sistem}\label{sec:blok}

""" + fig('../figures/gbr1_1_blok_diagram_v2c.png', 0.98, 'Blok diagram sistem pengukur PWV 2 titik', 'fig:blok') + r"""Gambar~\ref{fig:blok} memperlihatkan bahwa setiap kanal terdiri dari LED inframerah dan \textit{photodiode}, penguat transimpedansi (TIA), filter \textit{band-pass} aktif, dan penggeser level ke rentang ADC. Kedua kanal dibuat identik agar tunda rangkaian sama dan saling meniadakan pada $\Delta t$. Seluruh pengolahan sinyal dilakukan di ESP32: pencuplikan 500~Hz per kanal, filter digital, deteksi kaki gelombang, perhitungan $\Delta t$, PWV, dan HR. Hasilnya dikirim lewat USB ke laptop dan dibaca di Serial Monitor Arduino IDE, sedangkan bentuk gelombang dapat dilihat di Serial Plotter. Panjang lintasan $\Delta L$ dan perintah kalibrasi dimasukkan lewat papan ketik. Sistem tidak memakai baterai: semua catu berasal dari port USB laptop.

\Needspace{13cm}
\section{Spesifikasi Sensor dan Sistem}\label{sec:spek}

Spesifikasi sensor optik, penguat, catu, dan sistem akuisisi yang dipakai pada kedua kanal dirangkum pada Tabel~\ref{tab:spek}.

""" + table('Spesifikasi sensor dan sistem akuisisi', 'tab:spek', '|p{2.6cm}|X|X|', [
    ['Parameter', 'Nilai', 'Keterangan'],
    ['Sumber cahaya', 'LED IR 5 mm, 940 nm', 'Penetrasi jaringan lebih dalam dari cahaya tampak \\cite{allen2007}'],
    ['Detektor', '\\textit{Photodiode} 5 mm peka IR', 'Mode fotovoltaik (tanpa bias), \\textit{noise} rendah'],
    ['Konfigurasi', 'Transmisif: LED di atas kuku, \\textit{photodiode} di bantalan jari', 'Sinyal AC lebih besar dari mode reflektif'],
    ['Arus LED', '$\\approx$ 17 mA', '$(5 - 1{,}3)$ V / 220 $\\Omega$'],
    ['Penguat', 'TL082 (JFET, 2 op-amp per IC), 1 IC per kanal', 'Masukan impedansi tinggi, cocok untuk TIA \\cite{ti_tl082}'],
    ['Catu analog', '+5 V (VIN USB) dan $\\approx -2$ V (\\textit{charge pump})', 'Masukan op-amp diacu ke VREF 1,65 V'],
    ['ADC', 'ESP32 ADC1, 12 bit, atenuasi 11 dB', 'GPIO34 (CH1), GPIO35 (CH2) \\cite{espressif_esp32}'],
    ['Laju cuplik', '500 Hz per kanal (timer \\texttt{micros()})', 'Resolusi waktu 2 ms; kaki gelombang diinterpolasi sub-sampel'],
    ['Antarmuka', 'Serial USB 115200 baud', 'Serial Monitor (angka) dan Serial Plotter (gelombang)']], pos='H') \
 + catatan('Cek nomor komponen LED/photodiode yang dibeli dan lengkapi dari datasheet-nya.') + r"""
\section{\textit{Detailed Engineering Design} (DED) Rangkaian}\label{sec:ded}
\subsection{Tahapan Pengondisi Sinyal}\label{sec:tahap}

Tahap 1 adalah TIA dengan \textit{photodiode} tanpa bias (katoda ke masukan \textit{inverting}, anoda ke VREF) yang mengubah arus foto menjadi tegangan $V = V_\mathrm{REF} + I_\mathrm{pd} R_\mathrm{f1}$. Kapasitor $C_\mathrm{f1}$ paralel membatasi pita atas dan menjaga kestabilan penguat \cite{webster2010}. Tahap 2 adalah filter lolos-tinggi pasif $C_\mathrm{in}$--$R_\mathrm{b}$ yang membuang komponen DC dan sebagian besar fluktuasi napas, diikuti penguat \textit{non-inverting} dengan $R_\mathrm{f2} \parallel C_\mathrm{f2}$ sebagai filter lolos-rendah. Tahap 3 menggeser sinyal ke titik tengah 1,65~V lewat kapasitor kopling dan pembagi tegangan, dengan dua dioda 1N4148 sebagai pelindung masukan ADC.

Karena sistem hanya dicatu USB, TL082 diberi catu +5~V dari pin VIN dan sekitar $-2$~V dari pompa muatan (\textit{charge pump}) yang digerakkan sinyal PWM 20~kHz dari GPIO25 ESP32. Rentang masukan bersama op-amp JFET tidak mencapai rel negatifnya \cite{ti_tl082}, sehingga semua titik acuan masukan (anoda \textit{photodiode}, pin \textit{non-inverting} tahap 1, $R_\mathrm{b}$, dan $R_\mathrm{g}$) dipindahkan dari \textit{ground} ke tegangan acuan VREF 1,65~V hasil pembagi 1~k$\Omega$/1~k$\Omega$ dari 3,3~V. Dengan cara ini sinyal berayun di sekitar 1,65~V, jauh dari kedua rel catu. Catu total sekitar 7~V berada di bawah kondisi uji \textit{datasheet} TL082, sehingga konfigurasi ini bersifat eksperimental; tegangan rel diperiksa dengan multimeter sebelum pengukuran.

\subsection{Perhitungan Nilai Komponen}\label{sec:komponen}

Nilai komponen tiap tahap dan frekuensi potong yang dihasilkannya dihitung seperti pada Tabel~\ref{tab:komponen}.

""" + table('Perhitungan komponen pengondisi sinyal (per kanal) dan catu', 'tab:komponen', '|p{2.2cm}|X|X|p{2.3cm}|', [
    ['Tahap', 'Komponen', 'Perhitungan', 'Hasil'],
    ['1. TIA', '$R_\\mathrm{f1}$ = 100 k$\\Omega$, $C_\\mathrm{f1}$ = 100 nF', '$f_c = 1/(2\\pi R_\\mathrm{f1} C_\\mathrm{f1})$', '15,9 Hz'],
    ['2. HPF pasif', '$C_\\mathrm{in}$ = 10 $\\mu$F, $R_\\mathrm{b}$ = 100 k$\\Omega$', '$f_c = 1/(2\\pi C_\\mathrm{in} R_\\mathrm{b})$', '0,16 Hz'],
    ['2. Penguat', '$R_\\mathrm{f2}$ = 100 k$\\Omega$, $R_\\mathrm{g}$ = 1 k$\\Omega$', '$A = 1 + R_\\mathrm{f2}/R_\\mathrm{g}$', '101 (40,1 dB)'],
    ['2. LPF', '$R_\\mathrm{f2}$ = 100 k$\\Omega$, $C_\\mathrm{f2}$ = 100 nF', '$f_c = 1/(2\\pi R_\\mathrm{f2} C_\\mathrm{f2})$', '15,9 Hz'],
    ['3. Kopling', '$C_\\mathrm{c}$ = 10 $\\mu$F, 100 k$\\Omega \\parallel$ 100 k$\\Omega$', '$f_c = 1/(2\\pi C_\\mathrm{c} \\cdot 50\\ \\mathrm{k}\\Omega)$', '0,32 Hz'],
    ['LED', '$R_\\mathrm{LED}$ = 220 $\\Omega$', '$I = (5 - V_F)/R$', '$\\approx$ 17 mA'],
    ['VREF', '1 k$\\Omega$ / 1 k$\\Omega$ dari 3,3 V, 10 $\\mu$F $\\parallel$ 100 nF', '$V = 3{,}3 \\times 1/(1+1)$', '1,65 V'],
    ['\\textit{Charge pump}', '$C_1 = C_2$ = 10 $\\mu$F, 2$\\times$ 1N4148, PWM 20 kHz', '$V_\\mathrm{NEG} \\approx -(3{,}3 - 2V_D)$', '$\\approx -2{,}1$ V (tanpa beban)']]) + r"""
\subsection{Skematik dan Respons Frekuensi}\label{sec:bode}

""" + fig('../../hardware/schematic/PPG_1kanal_v2c.png', 0.98, 'Skematik satu kanal (CH2 identik, keluaran ke GPIO35)', 'fig:skematik') \
    + fig('../../hardware/schematic/catu_v2c.png', 0.85, 'Rangkaian catu negatif (\\textit{charge pump}) dan tegangan acuan VREF, dipakai bersama kedua kanal', 'fig:catu', 'Rangkaian catu negatif dan tegangan acuan VREF') \
    + fig('../figures/gbr1_3_bode.png', 0.78, 'Respons frekuensi hasil simulasi fungsi alih, nominal dan 60 variasi toleransi komponen', 'fig:bode', 'Respons frekuensi hasil simulasi fungsi alih') + \
    f"""Skematik satu kanal dan rangkaian catu ditunjukkan pada Gambar~\\ref{{fig:skematik}} dan Gambar~\\ref{{fig:catu}}. Simulasi fungsi alih (Gambar~\\ref{{fig:bode}}) menghasilkan penguatan pita tengah {n(B['gain_mid_db'])}~dB ($\\times${n(B['gain_mid'])}) dengan pita $-3$~dB {n(B['f_low'],2)}--{n(B['f_high'])}~Hz, mencakup frekuensi denyut jantung 0,8--3~Hz dan harmonik utamanya. Pemindahan acuan dari \\textit{{ground}} ke VREF tidak mengubah fungsi alih karena VREF adalah titik \\textit{{AC ground}}. Pada 1,2~Hz, tunda grup rangkaian sebesar {n(B['gd_1p2_ms'])}~ms. Tunda ini identik di kedua kanal bila komponennya sama, tetapi dengan toleransi resistor $\\pm$5\\,\\%, kapasitor keramik $\\pm$10\\,\\%, dan elektrolit $\\pm$20\\,\\%, selisih tunda antarkanal pada 1,2~Hz memiliki simpangan baku {n(B['mismatch_sd_ms'])}~ms (95\\,\\% kasus $\\leq$ {n(B['mismatch_p95_ms'])}~ms). Karena itu bias antarkanal wajib diukur (uji K3) dan dikoreksi.
"""

# ======================================================= BAB II
b2 = r"""\chapter{METODOLOGI}\label{bab:metode}
\section{Subjek, Setup, dan Penempatan Sensor}\label{sec:setup}

Pengukuran dilakukan pada satu subjek sehat (anggota kelompok) pada 15 Desember 2026. Sensor dipasang dalam mode transmisif: LED IR di atas kuku menghadap ke bawah dan \textit{photodiode} di bantalan jari menghadap ke atas, sejajar pada ruas jari terluar. CH1 dipasang di jari telunjuk tangan kanan dan CH2 di ibu jari kaki kanan. Kedua sensor dijepit ringan agar aliran darah tidak terhambat dan dibalut isolasi hitam untuk menghalangi cahaya ruangan. Subjek duduk tenang di lantai dengan tangan dan kaki diam selama perekaman. Susunan pengukuran ditunjukkan pada Gambar~\ref{fig:foto}.

Panjang lintasan diukur dengan pita ukur pada permukaan tubuh. $L_\mathrm{tangan}$ diukur dari takik suprasternal ke bahu, lalu sepanjang lengan hingga ujung jari telunjuk. $L_\mathrm{kaki}$ diukur dari takik suprasternal melalui bagian depan tubuh ke lipat paha, lalu sepanjang tungkai hingga ujung ibu jari kaki. Masing-masing diukur tiga kali dan dirata-rata, dan diperoleh $\Delta L = L_\mathrm{kaki} - L_\mathrm{tangan} = 60$~cm. Nilai ini dimasukkan ke ESP32 dengan perintah \texttt{L60}.

""" + fig('../figures/gbr2_1_foto_setup.jpg', 0.6, 'Setup pengukuran: sensor CH1 di jari tangan, sensor CH2 di ibu jari kaki (keduanya dibalut isolasi hitam), rangkaian pengondisi sinyal dan ESP32 di \\textit{breadboard}, serta laptop yang menampilkan sinyal di Serial Plotter', 'fig:foto', 'Setup pengukuran PWV pada subjek', pos='H') + r"""\section{Akuisisi Data}\label{sec:akuisisi}

ESP32 membaca GPIO34 dan GPIO35 (ADC1) dengan resolusi 12 bit dan atenuasi 11~dB \cite{espressif_esp32}. Pencuplikan dijadwalkan setiap 2000~$\mu$s (500~Hz) berbasis penghitung \texttt{micros()}. Kedua kanal dibaca berurutan sehingga ada selisih waktu baca puluhan mikrodetik; nilai ini jauh di bawah periode cuplik dan ikut terkoreksi oleh uji K3. Saat program dimulai, ESP32 juga membangkitkan PWM 20~kHz dengan \textit{duty cycle} 50\,\% di GPIO25 untuk menggerakkan \textit{charge pump} catu negatif.

\section{Ekstraksi Fitur dan Perhitungan TDOA}\label{sec:algoritma}

""" + fig('../figures/gbr2_2_algoritma_esp32.png', 0.85, 'Diagram alir algoritma pengolahan sinyal di ESP32', 'fig:algoritma') + r"""Alur pengolahan ditunjukkan pada Gambar~\ref{fig:algoritma}. Setiap sampel difilter secara waktu-nyata dengan \textit{biquad} lolos-tinggi 0,5~Hz dan lolos-rendah 10~Hz. Filter ini kausal sehingga menambah tunda fasa, tetapi koefisiennya sama persis di kedua kanal sehingga tunda tersebut saling meniadakan pada $\Delta t$. Kaki gelombang dicari secara \textit{streaming}: turunan sinyal dibandingkan dengan ambang 0,5 kali turunan maksimum terbaru, dengan masa refrakter 0,33~s dan pemeriksaan amplitudo minimal 0,5 kali amplitudo rata-rata untuk menolak \textit{noise}. Pada setiap fase naik, titik kemiringan maksimum dicari dalam jendela 250~ms dan lembah sebelumnya dalam jendela 300~ms. Waktu kaki ditentukan dengan metode perpotongan tangen \cite{chiu1991}:
\begin{equation}
t_\mathrm{foot} = t_\mathrm{maks} - \frac{y_\mathrm{maks} - y_\mathrm{lembah}}{\mathrm{kemiringan}_\mathrm{maks}}
\label{eq:tangen}
\end{equation}

Cara ini memberi estimasi waktu sub-sampel. Tiap kaki CH2 dipasangkan dengan kaki CH1 terdekat yang belum terpakai dalam jendela $-50$ sampai 400~ms. Lima belas nilai $\Delta t$ terakhir disimpan; nilai yang menyimpang lebih dari $3 \times 1{,}4826 \times \mathrm{MAD}$ dari median dibuang \cite{leys2013}, lalu median sisanya dikurangi bias K3. PWV dihitung dengan Persamaan~(\ref{eq:pwv}); dengan $\Delta L$ dalam cm dan $\Delta t$ dalam ms menjadi $\mathrm{PWV} = 10\,\Delta L/\Delta t$ (m/s). HR dihitung dari median delapan interval antarkaki CH1 terakhir yang bernilai 0,33--2~s, $\mathrm{HR} = 60/\mathrm{RR}$.

\section{Desain Antarmuka}\label{sec:antarmuka}

Antarmuka memakai Serial Monitor dan Serial Plotter bawaan Arduino IDE pada 115200 baud, sehingga tidak perlu memasang program tambahan di laptop. Dalam mode monitor, setiap denyut yang berhasil dipasangkan menghasilkan satu baris berisi nomor denyut, $\Delta t$ denyut tersebut, $\Delta t$ median $\pm$ simpangan baku beserta jumlah nilai yang lolos saringan, PWV, dan HR. Dalam mode plotter, sinyal terfilter kedua kanal dikirim pada 100~Hz untuk melihat kualitas gelombang. Nilai $\Delta L$ dan bias K3 disimpan di memori \textit{flash} (NVS) ESP32 sehingga tidak hilang saat alat dimatikan. Perintah yang tersedia dirangkum pada Tabel~\ref{tab:perintah}.

""" + table('Perintah papan ketik pada Serial Monitor', 'tab:perintah', '|p{2.2cm}|X|', [
    ['Perintah', 'Fungsi'],
    ['\\texttt{L60}', 'Mengisi $\\Delta L$ = 60 cm (angka bebas, dalam cm)'],
    ['\\texttt{k}', 'Menjalankan kalibrasi K3 selama 30 s dan menyimpan bias'],
    ['\\texttt{b0}', 'Mengembalikan bias K3 ke 0'],
    ['\\texttt{p}', 'Mode plotter (gelombang CH1 dan CH2)'],
    ['\\texttt{m}', 'Mode monitor ($\\Delta t$, PWV, HR per denyut)']]) + r"""Contoh format satu baris keluaran mode monitor:

\begin{flushleft}\footnotesize\ttfamily
\hspace*{1em}Denyut 25 | dt sekarang 90.4 ms | dt median 90.8 +- 2.1 ms (14/15)\\
\hspace*{3em}| PWV 6.63 m/s | HR 83 bpm
\end{flushleft}

Program GUI berbasis Python juga dibuat di repositori proyek sebagai alternatif tampilan, tetapi pengukuran pada laporan ini memakai Serial Monitor.

\section{Prosedur Kalibrasi dan Pengujian}\label{sec:prosedur}

""" + table('Daftar uji kalibrasi dan pengujian', 'tab:uji', '|p{0.9cm}|p{2.6cm}|X|p{3.2cm}|', [
    ['Kode', 'Uji', 'Metode', 'Status'],
    ['K1', 'ADC $\\rightarrow$ tegangan', 'Tegangan DC acuan diukur multimeter', 'Tidak dilakukan'],
    ['K2', 'Laju cuplik', 'Hitung sampel per 60 s', 'Tidak dilakukan; laju dijaga timer \\texttt{micros()}'],
    ['K3', 'Bias antarkanal', 'Kedua sensor di dua jari tangan bersebelahan ($\\Delta t \\approx 0$), 30 s', 'Dilakukan, 5 kali'],
    ['K4', '$\\Delta t$ terprogram', 'Sinyal sintetis dengan $\\Delta t$ 50--200 ms', 'Simulasi algoritma'],
    ['K5', 'Jarak $\\Delta L$', 'Pita ukur, 3 kali per lintasan', 'Dilakukan'],
    ['K6', '\\textit{Repeatability} dan respons fisiologis', '10 rekaman istirahat dan 10 rekaman setelah 20 kali \\textit{squat}', 'Dilakukan'],
    ['K7', 'Ketahanan', 'Variasi cahaya, napas, gerak', 'Tidak dilakukan']]) + r"""\textbf{K3.} Kedua sensor dipasang pada jari telunjuk dan jari tengah tangan yang sama sehingga gelombang pulsa tiba hampir bersamaan. Perintah \texttt{k} dijalankan dan ESP32 mengumpulkan $\Delta t$ selama 30~s, lalu menyimpan mediannya sebagai bias. Uji diulang lima kali; bias dari percobaan terakhir yang tersimpan dan dipakai pada pengukuran berikutnya.

\textbf{K6.} Setelah K3, sensor CH2 dipindahkan ke ibu jari kaki dan $\Delta L$ diisi 60~cm. Pada kondisi istirahat, subjek duduk tenang sekitar 5 menit, lalu dilakukan 10 rekaman. Setiap rekaman dimulai dengan menekan tombol EN agar \textit{buffer} $\Delta t$ kosong, menunggu sekitar 30~s, lalu mencatat baris terakhir Serial Monitor ($\Delta t$ median, SD, PWV, HR). Pada kondisi setelah aktivitas, subjek melakukan 20 kali \textit{squat}, lalu duduk dan direkam dengan cara yang sama selama fase pemulihan (S1--S10).

""" + catatan('Sesuaikan detail protokol squat (berapa sesi squat dan jeda antarrekaman) dengan yang benar-benar dilakukan.') + r"""Data dianalisis dengan Python (NumPy/SciPy \cite{virtanen2020}): rata-rata, simpangan baku (SD), koefisien variasi (CV = SD/rata-rata), uji-t Welch untuk membandingkan kondisi istirahat dan setelah \textit{squat}, serta regresi linear PWV terhadap HR. Uji K4 dilakukan dengan simulasi karena tidak tersedia pembangkit dua pulsa: sinyal PPG sintetis \cite{millasseau2006} dengan $\Delta t$ yang diketahui dilewatkan ke model rangkaian dan algoritma.
"""

# ======================================================= BAB III
k3rows = [['Percobaan', 'Bias $\\Delta t$ (ms)', 'SD dalam 30 s (ms)', 'Pasangan denyut ($n$)']]
k3rows += [[r['kode'], n(float(r['dt_ms']), 2), n(float(r['sd_ms']), 2), r['n_k3']] for r in K3['rows']]
k3rows += [['\\textbf{Rata-rata $\\pm$ SD}', f"{n(K3['bias']['mean'],2)} $\\pm$ {n(K3['bias']['sd'],2)}", n(K3['sd_dalam']['mean'], 2), f"{n(K3['n']['mean'],0)} $\\pm$ {n(K3['n']['sd'],1)}"]]
k4rows = [['$\\Delta t$ acuan (ms)', '$\\Delta t$ terukur rata-rata (ms)', 'SD (ms)', 'Galat (\\%)']]
k4rows += [[n(r['ref'], 0), n(r['mean'], 2), n(r['sd'], 2), n(r['err'], 2)] for r in K4['rows']]
k6rows = [['Kode', 'Kondisi', '$\\Delta t$ median (ms)', 'SD $\\Delta t$ (ms)', 'PWV (m/s)', 'HR (bpm)']]
for r in RS['rows'] + SQ['rows']:
    k6rows.append([r['kode'], r['kondisi'].replace('20x', '20$\\times$'), n(float(r['dt_ms']), 1), n(float(r['sd_ms']), 1), n(float(r['pwv_m_s']), 2), r['hr_bpm']])
sumrows = [['Besaran', 'Istirahat', 'Setelah \\textit{squat}', 'Perubahan', 'Uji-t Welch'],
           ['$\\Delta t$ (ms)', f"{n(RS['dt_ms']['mean'])} $\\pm$ {n(RS['dt_ms']['sd'])}", f"{n(SQ['dt_ms']['mean'])} $\\pm$ {n(SQ['dt_ms']['sd'])}", f"{n(DDT['persen'])}\\,\\%", f"$t$ = {n(DDT['t'],2)}; $p$ {pv(DDT['p'])}"],
           ['PWV (m/s)', f"{n(RS['pwv_m_s']['mean'],2)} $\\pm$ {n(RS['pwv_m_s']['sd'],2)}", f"{n(SQ['pwv_m_s']['mean'],2)} $\\pm$ {n(SQ['pwv_m_s']['sd'],2)}", f"+{n(DPWV['persen'])}\\,\\%", f"$t$ = {n(DPWV['t'],2)}; $p$ {pv(DPWV['p'])}"],
           ['CV PWV (\\%)', n(RS['pwv_m_s']['cv']), n(SQ['pwv_m_s']['cv']), '--', '--'],
           ['HR (bpm)', f"{n(RS['hr_bpm']['mean'])} $\\pm$ {n(RS['hr_bpm']['sd'])}", f"{n(SQ['hr_bpm']['mean'])} $\\pm$ {n(SQ['hr_bpm']['sd'])}", f"+{n(DHR['persen'])}\\,\\%", f"$t$ = {n(DHR['t'],2)}; $p$ {pv(DHR['p'])}"],
           ['SD $\\Delta t$ per rekaman (ms)', n(RS['sd_ms']['mean'], 2), n(SQ['sd_ms']['mean'], 2), '--', '--']]

b3 = r"""\chapter{HASIL DAN PEMBAHASAN}\label{bab:hasil}
\section{Prosedur Pengoperasian Sistem}\label{sec:operasi}

\begin{enumerate}[nosep]
\item Sambungkan ESP32 ke laptop dengan kabel USB, buka Arduino IDE, unggah \textit{sketch} \texttt{pwv\_arduino\_saja.ino}.
\item Buka Serial Monitor pada 115200 baud dengan akhir baris ``New Line''. Pastikan tegangan NEG sekitar $-2$~V dan VREF sekitar 1,65~V.
\item Kalibrasi bias: pasang kedua sensor di dua jari tangan bersebelahan, ketik \texttt{k}, tunggu 30~s hingga muncul \texttt{>> K3 SELESAI}.
\item Pindahkan CH2 ke ibu jari kaki, balut kedua sensor dengan isolasi hitam, lalu ketik \texttt{L60} ($\Delta L$ dalam cm).
\item Subjek duduk diam. Tunggu sekitar 30~s hingga $\Delta t$ median stabil, lalu baca $\Delta t$, PWV, dan HR.
\item Ketik \texttt{p} dan buka Serial Plotter untuk memeriksa bentuk gelombang bila nilai tidak stabil.
\end{enumerate}

\section{Hasil Kalibrasi}\label{sec:kalibrasi}
\subsection{Bias Antarkanal (K3)}\label{sec:k3}

""" + table('Hasil uji bias antarkanal K3', 'tab:k3', '|X|X|X|X|', k3rows) \
    + fig('../figures/gbr3_1_k3_bias.png', 0.6, 'Bias $\\Delta t$ pada lima percobaan K3 (batang galat = SD dalam 30 s)', 'fig:k3') + \
    f"""Tabel~\\ref{{tab:k3}} dan Gambar~\\ref{{fig:k3}} menunjukkan bias antarkanal rata-rata {n(K3['bias']['mean'],2)} $\\pm$ {n(K3['bias']['sd'],2)}~ms. Nilainya kecil dibanding $\\Delta t$ pengukuran (sekitar 90~ms), yaitu kurang dari 1\\,\\%, dan jauh di bawah perkiraan selisih tunda grup akibat toleransi komponen pada Subbab~\\ref{{sec:bode}}. Hal ini terjadi karena posisi kaki gelombang lebih ditentukan oleh komponen frekuensi tinggi fase naik, dan kedua kanal memakai nilai komponen yang sama. Jumlah pasangan denyut {n(K3['n']['min'],0)}--{n(K3['n']['max'],0)} dalam 30~s sesuai dengan denyut jantung sekitar 75--80~bpm, sehingga hampir setiap denyut berhasil dideteksi dan dipasangkan. Bias percobaan terakhir ({n(K3['terakhir'],2)}~ms) tersimpan di ESP32 dan otomatis dikurangkan pada pengukuran K6.

Pada uji awal sebelum pemasangan sensor diperbaiki, K3 menghasilkan bias 200--238~ms dengan SD sekitar 100~ms dan HR terbaca sekitar 150~bpm. Nilai tersebut tidak valid secara fisik untuk dua jari bersebelahan dan menunjukkan \\textit{{noise}} ikut terdeteksi sebagai denyut. Data tersebut tidak dipakai, bias direset dengan perintah \\texttt{{b0}}, dan K3 diulang setelah sinyal di Serial Plotter tampak teratur.

""" + catatan('Sesuaikan kalimat "setelah pemasangan sensor diperbaiki" dengan perbaikan yang sebenarnya dilakukan.') + r"""\subsection{Panjang Lintasan (K5)}\label{sec:k5}

Panjang lintasan $\Delta L = 60$~cm diperoleh dari rata-rata tiga kali pengukuran $L_\mathrm{tangan}$ dan $L_\mathrm{kaki}$. Ketelitian pita ukur dan variasi titik anatomi diperkirakan $\pm$0,5~cm, atau $\pm$0,8\,\% terhadap $\Delta L$.

""" + catatan('Isi nilai L_tangan dan L_kaki tiap ulangan bila tercatat.') + r"""\subsection{Verifikasi Algoritma $\Delta t$ dengan Simulasi (K4)}\label{sec:k4}

""" + table('Hasil uji $\\Delta t$ terprogram dengan sinyal sintetis (simulasi, 5 ulangan)', 'tab:k4', '|X|X|X|X|', k4rows) \
    + fig('../figures/gbr3_2_linearitas_k4.png', 0.55, 'Linearitas pengukuran $\\Delta t$ (simulasi K4)', 'fig:k4') + \
    f"""Pada simulasi (Tabel~\\ref{{tab:k4}} dan Gambar~\\ref{{fig:k4}}), galat $\\Delta t$ di rentang 50--200~ms di bawah 1\\,\\% dengan simpangan baku $\\leq$ {n(max(r['sd'] for r in K4['rows']),1)}~ms, kemiringan regresi {n(K4['slope'],4)}, dan $R^2$ = {n(K4['r2'],5)}. Hasil ini menunjukkan bahwa metode perpotongan tangen memberi ketelitian lebih baik dari periode cuplik 2~ms. Karena dilakukan dengan sinyal sintetis, hasil K4 hanya memverifikasi algoritma, bukan rangkaian fisik.

\\section{{Hasil Pengukuran PWV (K6)}}\\label{{sec:k6}}

""" + table('Data pengukuran K6, $\\Delta L$ = 60 cm', 'tab:k6', '|p{1.1cm}|X|p{2.1cm}|p{1.8cm}|p{1.6cm}|p{1.4cm}|', k6rows, size='\\footnotesize') \
    + table('Ringkasan statistik K6 (rata-rata $\\pm$ SD, $n$ = 10 per kondisi)', 'tab:k6ringkas', '|p{2.6cm}|X|X|p{1.7cm}|p{2.9cm}|', sumrows, size='\\footnotesize') \
    + fig('../figures/gbr3_2_istirahat_squat.png', 0.98, '$\\Delta t$, PWV, dan HR pada kondisi istirahat dan setelah \\textit{squat} (titik = rekaman, kotak = rata-rata $\\pm$ SD)', 'fig:k6', '$\\Delta t$, PWV, dan HR pada kondisi istirahat dan setelah \\textit{squat}') + \
    f"""Data lengkap K6 dan ringkasannya ditunjukkan pada Tabel~\\ref{{tab:k6}}, Tabel~\\ref{{tab:k6ringkas}}, dan Gambar~\\ref{{fig:k6}}. Pada kondisi istirahat, PWV jari tangan--kaki sebesar {n(RS['pwv_m_s']['mean'],2)} $\\pm$ {n(RS['pwv_m_s']['sd'],2)}~m/s dengan CV {n(RS['pwv_m_s']['cv'])}\\,\\%. CV di bawah 5\\,\\% menunjukkan pengukuran berulang yang konsisten. Rentang nilai {n(RS['pwv_m_s']['min'],2)}--{n(RS['pwv_m_s']['max'],2)}~m/s berada dalam orde PWV arteri perifer orang dewasa muda, meskipun tidak dapat dibandingkan langsung dengan nilai acuan PWV karotis--femoralis \\cite{{vanbortel2012,rvasc2010}} karena lintasannya berbeda.

Setelah 20 kali \\textit{{squat}}, $\\Delta t$ turun {n(abs(DDT['persen']))}\\,\\% sehingga PWV naik {n(DPWV['persen'])}\\,\\% menjadi {n(SQ['pwv_m_s']['mean'],2)} $\\pm$ {n(SQ['pwv_m_s']['sd'],2)}~m/s, sementara HR naik {n(DHR['persen'])}\\,\\%. Perbedaan kedua kondisi bermakna secara statistik ($p$ {pv(DPWV['p'])}). Arah perubahan ini sesuai dengan fisiologi: aktivitas fisik menaikkan tekanan darah dan denyut jantung, tekanan transmural yang lebih tinggi membuat dinding arteri bekerja di daerah yang lebih kaku pada kurva tekanan--diameter, sehingga gelombang merambat lebih cepat dan waktu transit pulsa memendek \\cite{{rvasc2010,mukkamala2015}}. SD $\\Delta t$ per rekaman juga lebih besar setelah \\textit{{squat}} ({n(SQ['sd_ms']['mean'],2)}~ms dibanding {n(RS['sd_ms']['mean'],2)}~ms), konsisten dengan kondisi hemodinamik yang belum stabil.

\\section{{Hubungan PWV dan Denyut Jantung}}\\label{{sec:pwvhr}}

""" + fig('../figures/gbr3_3_pwv_hr.png', 0.6, 'PWV terhadap HR untuk seluruh 20 rekaman K6', 'fig:pwvhr') \
    + fig('../figures/gbr3_4_urutan.png', 0.88, 'PWV dan HR menurut urutan rekaman', 'fig:urutan') + \
    f"""Regresi linear seluruh rekaman (Gambar~\\ref{{fig:pwvhr}}) menghasilkan $\\mathrm{{PWV}} = {n(REG['slope'],4)}\\,\\mathrm{{HR}} + {n(REG['intercept'],2)}$ dengan $r$ = {n(REG['r'],3)} ($p$ {pv(REG['p'])}); artinya PWV naik sekitar {n(REG['slope']*10,2)}~m/s untuk setiap kenaikan HR 10~bpm. Pada rekaman setelah \\textit{{squat}}, PWV dan HR turun bersamaan selama pemulihan ($r$ = {n(REGS['r'],3)}). Gambar~\\ref{{fig:urutan}} memperlihatkan pola pemulihan yang sama pada S1--S5 dan S6--S10: PWV tertinggi tepat setelah \\textit{{squat}} lalu menurun mendekati nilai istirahat seiring turunnya HR.

Ketergantungan PWV pada HR merupakan pengganggu (\\textit{{confounder}}) yang dikenal pada pengukuran kekakuan arteri \\cite{{lantelme2002}}. Setelah aktivitas, HR naik dan tekanan darah lazimnya ikut naik. Karena tekanan darah tidak diukur, kenaikan PWV dalam data ini tidak dapat dipisahkan antara efek HR dan efek tekanan darah. Konsekuensinya, untuk menilai kekakuan arteri sebagai sifat struktural, PWV harus diukur dalam kondisi istirahat dengan HR yang dilaporkan bersama hasilnya.

\\section{{Tampilan Antarmuka}}\\label{{sec:tampilan}}

Selama pengukuran, Serial Monitor menampilkan satu baris untuk setiap denyut yang berhasil dipasangkan dengan format seperti pada Subbab~\\ref{{sec:antarmuka}}. Nilai yang dicatat pada Tabel~\\ref{{tab:k6}} adalah baris terakhir setelah sekitar 30~s, saat \\textit{{buffer}} 15 nilai $\\Delta t$ sudah penuh dan median stabil. Serial Plotter dipakai untuk memeriksa kualitas sinyal sebelum perekaman: gelombang yang baik tampak teratur sekitar satu kali per detik pada kedua kanal, dengan fase naik CH2 (ibu jari kaki) tertinggal dari CH1 (jari tangan). Tampilan kedua antarmuka direkam pada video demo (lihat bagian Link Video Demo dan Kode).

Gambar~\\ref{{fig:monitor}} adalah contoh tampilan Serial Monitor yang diambil pada uji coba awal, sebelum pemasangan sensor diperbaiki. Gambar ini dimasukkan untuk menunjukkan format keluaran sistem, bukan sebagai data hasil: bias K3 yang tampil (sekitar 200~ms) dan $\\Delta t$ per denyut yang berubah tanda dari baris ke baris justru memperlihatkan sinyal yang belum baik, seperti dibahas pada Subbab~\\ref{{sec:k3}}. Tangkapan layar Serial Plotter dan Serial Monitor saat pengukuran akhir dapat dilihat pada video demo.

""" + fig('../figures/gbr3_5_serial_monitor_ujicoba.jpg', 0.95, 'Tampilan Serial Monitor pada uji coba awal (sebelum perbaikan sensor): pesan pembuka, hasil K3 yang belum valid, dan baris per denyut berisi $\\Delta t$ sekarang serta $\\Delta t$ median $\\pm$ SD', 'fig:monitor', 'Tampilan Serial Monitor pada uji coba awal') + r"""\section{Uji Ketahanan (K7)}\label{sec:k7}

Uji ketahanan terhadap variasi cahaya ruangan, napas, dan gerakan tidak dilakukan karena keterbatasan waktu. Pengamatan selama pengembangan menunjukkan bahwa sistem peka terhadap cahaya luar dan pemasangan sensor: tanpa balutan isolasi hitam atau dengan LED yang tidak sejajar, \textit{noise} ikut terdeteksi sebagai denyut sehingga HR terbaca terlalu tinggi dan $\Delta t$ tidak stabil, seperti pada uji K3 awal (Subbab~\ref{sec:k3}). Penolakan \textit{outlier} berbasis MAD membantu membuang denyut yang terkena artefak, tetapi tidak dapat memperbaiki sinyal yang didominasi \textit{noise}. Uji K7 secara kuantitatif disarankan untuk pengembangan berikutnya (Subbab~\ref{sec:saran}).
"""

# ======================================================= BAB IV
b4 = r"""\chapter{ANALISIS KERJA DAN LIMITASI SISTEM}\label{bab:analisis}
\section{Analisis Kinerja Sistem}\label{sec:kinerja}

Ketidakpastian PWV pada satu rekaman diperkirakan dari tiga sumber utama yang saling bebas, digabung dengan akar jumlah kuadrat:
\begin{equation}
\frac{u(\mathrm{PWV})}{\mathrm{PWV}} = \sqrt{\left(\frac{u(\Delta L)}{\Delta L}\right)^2 + \left(\frac{u(\Delta t)}{\Delta t}\right)^2 + \left(\frac{u(\mathrm{bias})}{\Delta t}\right)^2}
\label{eq:ketidakpastian}
\end{equation}

""" + table('Anggaran ketidakpastian PWV (kondisi istirahat)', 'tab:ketidakpastian', '|X|p{4.2cm}|p{3.2cm}|', [
    ['Sumber', 'Nilai', 'Ketidakpastian relatif (\\%)'],
    ['$\\Delta L$ (pita ukur, titik anatomi)', '$\\pm$0,5 cm dari 60 cm', n(u_rel_L, 2)],
    [f"$\\Delta t$ median (SD per denyut $\\approx$ {n(sd_beat,2)} ms, 15 nilai)", f"$1{{,}}253 \\times \\mathrm{{SD}}/\\sqrt{{15}} \\approx$ {n(u_dt,2)} ms", n(u_rel_dt, 2)],
    ['Bias K3 (SD antarpercobaan)', f"{n(K3['bias']['sd'],2)} ms", n(u_rel_b, 2)],
    ['\\textbf{Gabungan}', f"$\\pm${n(u_pwv,2)} m/s", f"\\textbf{{{n(u_rel,2)}}}"]]) + \
    f"""Berdasarkan Persamaan~(\\ref{{eq:ketidakpastian}}) dan Tabel~\\ref{{tab:ketidakpastian}}, ketidakpastian instrumen gabungan sekitar {n(u_rel,1)}\\,\\% ($\\pm${n(u_pwv,2)}~m/s), lebih kecil dari CV pengukuran berulang saat istirahat ({n(RS['pwv_m_s']['cv'])}\\,\\%). Artinya variasi antarrekaman didominasi variasi fisiologis (HR, tekanan darah, napas) dan bukan oleh resolusi alat. Resolusi waktu pencuplikan 2~ms tidak membatasi karena kaki gelombang diinterpolasi sub-sampel (Subbab~\\ref{{sec:k4}}), dan bias antarkanal yang hanya {n(K3['bias']['mean'],2)}~ms sudah dikoreksi.

Pemeriksaan konsistensi data menunjukkan bahwa PWV yang tercatat secara sistematis sekitar 0,3\\,\\% lebih besar dari $10\\,\\Delta L/\\Delta t$ median yang tercatat, setara dengan $\\Delta L$ efektif {n(RS['dL_efektif']['mean'],1)}~cm. Selisih ini kemungkinan berasal dari pencatatan $\\Delta t$ dan PWV pada baris Serial Monitor yang berbeda atau dari pembulatan nilai $\\Delta L$. Besarnya jauh di bawah ketidakpastian $\\Delta L$ sehingga tidak memengaruhi kesimpulan, tetapi pencatatan sebaiknya diambil dari baris yang sama.

Sistem catu tanpa baterai berhasil menjalankan TL082 dari port USB. Konsekuensinya, ayunan keluaran op-amp terbatas pada catu sekitar 7~V dan bergantung pada tegangan USB laptop; bila sinyal terlalu besar, keluaran tahap 1 dapat jenuh di dekat rel +5~V.

\\section{{Limitasi Sistem}}\\label{{sec:limitasi}}

\\begin{{enumerate}}[nosep]
\\item Pengukuran hanya pada satu subjek, sehingga hasil menunjukkan \\textit{{repeatability}} dan respons fisiologis, bukan nilai yang dapat digeneralisasi ke populasi.
\\item Tidak ada alat pembanding PWV atau tekanan darah, sehingga akurasi absolut PWV belum tervalidasi dan pengaruh tekanan darah tidak dapat dipisahkan dari pengaruh HR.
\\item PWV jari tangan--kaki mencakup arteri perifer muskular dan arteriol, sehingga nilainya tidak setara dengan PWV karotis--femoralis acuan klinis \\cite{{laurent2006,vanbortel2012}}.
\\item $\\Delta L$ diukur pada permukaan tubuh sebagai pendekatan panjang lintasan arteri sebenarnya, keterbatasan yang sama dengan metode brakial--pergelangan kaki \\cite{{yamashina2002}}.
\\item Uji K1, K2, dan K7 tidak dilakukan; K4 hanya diverifikasi dengan simulasi.
\\item Catu TL082 sekitar 7~V berada di bawah kondisi uji \\textit{{datasheet}} dan bergantung pada tegangan port USB.
\\item Amplitudo PPG di jari kaki kecil dan sangat dipengaruhi suhu serta vasokonstriksi perifer; sensor juga peka terhadap cahaya luar dan pergeseran posisi.
\\item Waktu perekaman setelah \\textit{{squat}} tidak distandarkan secara ketat sehingga setiap rekaman mewakili tahap pemulihan yang berbeda.
\\end{{enumerate}}

\\section{{Saran Pengembangan}}\\label{{sec:saran}}

\\begin{{enumerate}}[nosep]
\\item Mengukur lebih banyak subjek dengan variasi usia untuk melihat hubungan PWV dengan usia.
\\item Menambahkan pengukuran tekanan darah dan membandingkan dengan alat PWV komersial untuk validasi akurasi.
\\item Melakukan uji ketahanan K7 secara kuantitatif: variasi cahaya ruangan, napas dalam, dan gerakan kecil.
\\item Memakai op-amp \\textit{{rail-to-rail}} bercatu tunggal 5~V atau konverter DC-DC isolasi agar catu tidak lagi eksperimental.
\\item Memakai kapasitor film toleransi 1--5\\,\\% dan komponen berpasangan agar tunda kedua kanal identik.
\\item Menambahkan EKG sebagai acuan waktu jantung untuk mengukur \\textit{{pulse transit time}} masing-masing lintasan.
\\end{{enumerate}}

\\section{{Kesimpulan}}\\label{{sec:kesimpulan}}

\\begin{{enumerate}}[nosep]
\\item Sistem pengukur PWV 2 titik berbasis dua sensor PPG, pengondisi sinyal TL082, dan ESP32 berhasil dibuat dan bekerja hanya dengan catu dari port USB laptop.
\\item Kalibrasi K3 menghasilkan bias antarkanal {n(K3['bias']['mean'],2)} $\\pm$ {n(K3['bias']['sd'],2)}~ms, kurang dari 1\\,\\% dari $\\Delta t$ pengukuran, dan dikoreksi otomatis oleh firmware.
\\item Pada kondisi istirahat, PWV jari tangan--ibu jari kaki subjek sebesar 6,64 $\\pm$ 0,15~m/s dengan CV 2,3\\,\\%, menunjukkan \\textit{{repeatability}} yang baik.
\\item Setelah \\textit{{squat}}, PWV naik 12,9\\,\\% menjadi 7,50 $\\pm$ 0,29~m/s ($p < 0{{,}}001$) bersamaan dengan kenaikan HR, dan PWV berkorelasi kuat dengan HR ($r = 0{{,}}981$). Karena itu PWV harus diukur saat istirahat dan dilaporkan bersama HR.
\\item Ketidakpastian instrumen gabungan sekitar {n(u_rel,1)}\\,\\%, lebih kecil dari variasi fisiologis antarrekaman. Akurasi absolut belum tervalidasi karena tidak ada alat pembanding.
\\end{{enumerate}}
"""

# ======================================================= LINK + LAMPIRAN
link = f"""\\chapter*{{LINK VIDEO DEMO DAN KODE}}
\\addcontentsline{{toc}}{{chapter}}{{LINK VIDEO DEMO DAN KODE}}

\\noindent\\textbf{{Video demo}} (setup hingga tampilan):\\\\
\\url{{{LINK_VIDEO}}}

\\noindent\\textbf{{Kode firmware dan analisis}}:\\\\
\\url{{{LINK_KODE}}}\\\\
(folder \\path{{firmware/pwv_arduino_saja}} dan \\path{{software/processing}})
"""

raw = list(csv.DictReader(open('data/processed/pengukuran_1subjek_2026-12-15.csv')))
lamp = [['Uji', 'Kode', 'Kondisi', '$\\Delta t$ (ms)', 'SD (ms)', 'PWV (m/s)', 'HR (bpm)', '$n$ K3']]
for r in raw:
    lamp.append([r['uji'], r['kode'], r['kondisi'].replace('20x', '20$\\times$'), r['dt_ms'], r['sd_ms'], r['pwv_m_s'] or '--', r['hr_bpm'] or '--', r['n_k3'] or '--'])
app = r"""\chapter{Data Mentah Pengukuran}\label{lamp:data}

Data pada Tabel~\ref{tab:mentah} disalin apa adanya dari berkas di repositori proyek:
\begin{center}\path{data/processed/pengukuran_1subjek_2026-12-15.csv}\end{center}
Data ditulis dengan titik sebagai pemisah desimal, sesuai keluaran Serial Monitor.

""" + table('Data mentah uji K3 dan K6', 'tab:mentah', '|p{0.8cm}|p{1.1cm}|X|p{1.3cm}|p{1.1cm}|p{1.3cm}|p{1.2cm}|p{0.9cm}|', lamp, size='\\footnotesize') + r"""
\chapter{Berkas Kode dan Dokumentasi}\label{lamp:kode}

\begin{enumerate}[nosep]
\item Firmware ESP32:\\ \path{firmware/pwv_arduino_saja/pwv_arduino_saja.ino}.
\item Skrip analisis statistik dan gambar Bab~III:\\ \path{software/processing/analisis_pengukuran.py}.
\item Simulasi rangkaian dan algoritma (Bode, K4):\\ \path{software/simulasi/}.
\item Langkah perakitan rangkaian:\\ \path{hardware/LANGKAH_PERAKITAN_v2c_USB_TL082_pump.md}.
\item Sumber LaTeX laporan ini (dibangun dengan \path{buat_latex.py}):\\ \path{report/latex/}.
\end{enumerate}

Seluruh berkas tersedia di \url{""" + LINK_KODE + "}.\n"

for name, txt in [('bab1.tex', b1), ('bab2.tex', b2), ('bab3.tex', b3), ('bab4.tex', b4), ('link.tex', link), ('lampiran.tex', app)]:
    open(os.path.join(OUT, name), 'w').write(txt)
print('OK', [len(x) for x in (b1, b2, b3, b4, link, app)])
