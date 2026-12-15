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

Kekakuan arteri bertambah seiring usia dan lebih tinggi pada penderita hipertensi maupun diabetes. Kekakuan ini terbukti menjadi prediktor kejadian kardiovaskular dan kematian yang tidak bergantung pada faktor risiko lain \cite{laurent2006,vlachopoulos2010}. Cara yang paling umum untuk menilainya adalah mengukur kecepatan gelombang pulsa (\textit{pulse wave velocity}, PWV). Semakin kaku dinding arteri, semakin cepat gelombang tekanan merambat. Di klinik, acuan yang dipakai adalah PWV karotis--femoralis \cite{vanbortel2012}, dan nilai normalnya bergantung pada usia serta tekanan darah \cite{rvasc2010}. Pengukuran karotis--femoralis membutuhkan tonometri dan operator terlatih, sehingga banyak dikembangkan metode perifer yang lebih praktis, contohnya PWV brakial--pergelangan kaki \cite{yamashina2002}.

Pada proyek ini PWV diukur di dua titik perifer menggunakan fotopletismografi (PPG), yaitu metode optik untuk mendeteksi perubahan volume darah di pembuluh darah kecil \cite{allen2007,elgendi2012}. Sensor CH1 dipasang di jari telunjuk tangan dan CH2 di ibu jari kaki. Lintasan ke tangan lebih pendek, jadi gelombang pulsa sampai di jari tangan lebih dulu. PWV kemudian dihitung dari selisih panjang lintasan dibagi selisih waktu tibanya (\textit{time difference of arrival}, TDOA):
\begin{equation}
\mathrm{PWV} = \frac{\Delta L}{\Delta t} = \frac{L_\mathrm{kaki} - L_\mathrm{tangan}}{t_\mathrm{foot,CH2} - t_\mathrm{foot,CH1}}
\label{eq:pwv}
\end{equation}
dengan $L_\mathrm{kaki}$ dan $L_\mathrm{tangan}$ jarak permukaan tubuh dari takik suprasternal ke titik sensor (m), dan $t_\mathrm{foot}$ waktu kaki (\textit{foot}) gelombang pada tiap kanal (s). Kaki gelombang dipakai sebagai acuan waktu karena bagian ini paling sedikit terpengaruh gelombang pantul \cite{chiu1991}. Kecepatan gelombang juga dipengaruhi tekanan darah dan denyut jantung \cite{rvasc2010,lantelme2002}, jadi alat ini juga menampilkan denyut jantung (HR).

\section{Blok Diagram Sistem}\label{sec:blok}

""" + fig('../figures/gbr1_1_blok_diagram_v2c.png', 0.98, 'Blok diagram sistem pengukur PWV 2 titik', 'fig:blok') + r"""Blok diagram sistem ditunjukkan pada Gambar~\ref{fig:blok}. Tiap kanal berisi LED inframerah dan \textit{photodiode}, penguat transimpedansi (TIA), filter \textit{band-pass} aktif, dan penggeser level supaya sinyal masuk ke rentang ADC. Kedua kanal dibuat sama persis agar tunda dari rangkaian juga sama dan hilang ketika dihitung selisihnya. Semua pengolahan sinyal dikerjakan oleh ESP32, mulai dari pencuplikan 500~Hz per kanal, filter digital, deteksi kaki gelombang, sampai perhitungan $\Delta t$, PWV, dan HR. Hasilnya dikirim lewat USB dan dibaca di Serial Monitor Arduino IDE, sedangkan bentuk gelombangnya dapat dilihat di Serial Plotter. Nilai $\Delta L$ dan perintah kalibrasi diketik dari laptop. Alat ini tidak memakai baterai karena semua catu diambil dari port USB laptop.

\Needspace{13cm}
\section{Spesifikasi Sensor dan Sistem}\label{sec:spek}

Spesifikasi sensor, penguat, catu, dan sistem akuisisi yang dipakai pada kedua kanal ditunjukkan pada Tabel~\ref{tab:spek}.

""" + table('Spesifikasi sensor dan sistem akuisisi', 'tab:spek', '|p{2.6cm}|X|X|', [
    ['Parameter', 'Nilai', 'Keterangan'],
    ['Sumber cahaya', 'LED IR 5 mm, 940 nm', 'Penetrasi jaringan lebih dalam dari cahaya tampak \\cite{allen2007}'],
    ['Detektor', '\\textit{Photodiode} 5 mm peka IR', 'Mode fotovoltaik (tanpa bias) agar \\textit{noise} rendah'],
    ['Konfigurasi', 'Transmisif: LED di atas kuku, \\textit{photodiode} di bantalan jari', 'Sinyal AC lebih besar dari mode reflektif'],
    ['Arus LED', '$\\approx$ 17 mA', '$(5 - 1{,}3)$ V / 220 $\\Omega$'],
    ['Penguat', 'TL082 (JFET, 2 op-amp per IC), 1 IC per kanal', 'Masukan impedansi tinggi, cocok untuk TIA \\cite{ti_tl082}'],
    ['Catu analog', '+5 V (VIN USB) dan $\\approx -2$ V (\\textit{charge pump})', 'Masukan op-amp diacu ke VREF 1,65 V'],
    ['ADC', 'ESP32 ADC1, 12 bit, atenuasi 11 dB', 'GPIO34 (CH1), GPIO35 (CH2) \\cite{espressif_esp32}'],
    ['Laju cuplik', '500 Hz per kanal (timer \\texttt{micros()})', 'Resolusi waktu 2 ms; kaki gelombang diinterpolasi sub-sampel'],
    ['Antarmuka', 'Serial USB 115200 baud', 'Serial Monitor (angka) dan Serial Plotter (gelombang)']], pos='H') \
 + r"""
\section{\textit{Detailed Engineering Design} (DED) Rangkaian}\label{sec:ded}
\subsection{Tahapan Pengondisi Sinyal}\label{sec:tahap}

Tahap 1 berupa TIA. \textit{Photodiode} dipasang tanpa bias, katodanya ke masukan \textit{inverting} dan anodanya ke VREF, sehingga arus foto diubah menjadi tegangan $V = V_\mathrm{REF} + I_\mathrm{pd} R_\mathrm{f1}$. Kapasitor $C_\mathrm{f1}$ yang diparalel dengan $R_\mathrm{f1}$ membatasi pita atas sekaligus menjaga penguat tetap stabil \cite{webster2010}. Tahap 2 terdiri dari filter lolos-tinggi pasif $C_\mathrm{in}$--$R_\mathrm{b}$ untuk membuang komponen DC dan sebagian besar fluktuasi akibat napas, lalu penguat \textit{non-inverting} dengan $R_\mathrm{f2} \parallel C_\mathrm{f2}$ yang sekaligus menjadi filter lolos-rendah. Tahap 3 menggeser sinyal ke 1,65~V melalui kapasitor kopling dan pembagi tegangan. Dua dioda 1N4148 dipasang untuk melindungi pin ADC.

Karena hanya memakai catu USB, TL082 diberi +5~V dari pin VIN dan sekitar $-2$~V dari pompa muatan (\textit{charge pump}) yang digerakkan PWM 20~kHz dari GPIO25 ESP32. Rentang masukan op-amp JFET tidak sampai ke rel negatifnya \cite{ti_tl082}, jadi semua titik acuan masukan (anoda \textit{photodiode}, pin \textit{non-inverting} tahap 1, $R_\mathrm{b}$, dan $R_\mathrm{g}$) dipindah dari \textit{ground} ke VREF 1,65~V. VREF diambil dari pembagi 1~k$\Omega$/1~k$\Omega$ pada 3,3~V. Dengan begitu sinyal berayun di sekitar 1,65~V dan tidak mendekati kedua rel catu. Total catu sekitar 7~V ini masih di bawah kondisi uji pada \textit{datasheet} TL082, jadi konfigurasinya masih bersifat eksperimental. Sebelum pengukuran, tegangan rel selalu dicek dengan multimeter.

\subsection{Perhitungan Nilai Komponen}\label{sec:komponen}

Perhitungan nilai komponen tiap tahap beserta frekuensi potongnya ditunjukkan pada Tabel~\ref{tab:komponen}.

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
    f"""Skematik satu kanal ada pada Gambar~\\ref{{fig:skematik}} dan rangkaian catunya pada Gambar~\\ref{{fig:catu}}. Dari simulasi fungsi alih (Gambar~\\ref{{fig:bode}}), penguatan pita tengah sebesar {n(B['gain_mid_db'])}~dB ($\\times${n(B['gain_mid'])}) dengan pita $-3$~dB {n(B['f_low'],2)}--{n(B['f_high'])}~Hz. Rentang ini sudah mencakup frekuensi denyut jantung 0,8--3~Hz beserta harmonik utamanya. Memindahkan acuan dari \\textit{{ground}} ke VREF tidak mengubah fungsi alih karena VREF berlaku sebagai \\textit{{AC ground}}. Tunda grup rangkaian pada 1,2~Hz sebesar {n(B['gd_1p2_ms'])}~ms. Kalau komponen kedua kanal sama, tunda ini juga sama. Namun dengan toleransi resistor $\\pm$5\\,\\%, kapasitor keramik $\\pm$10\\,\\%, dan elektrolit $\\pm$20\\,\\%, selisih tunda kedua kanal pada 1,2~Hz memiliki simpangan baku {n(B['mismatch_sd_ms'])}~ms (95\\,\\% kasus $\\leq$ {n(B['mismatch_p95_ms'])}~ms). Oleh karena itu bias antarkanal perlu diukur lewat uji K3 lalu dikoreksi.
"""

# ======================================================= BAB II
b2 = r"""\chapter{METODOLOGI}\label{bab:metode}
\section{Subjek, Setup, dan Penempatan Sensor}\label{sec:setup}

Pengukuran dilakukan pada satu subjek sehat, yaitu salah satu anggota kelompok, pada 15 Desember 2026. Sensor dipasang secara transmisif: LED IR di atas kuku menghadap ke bawah dan \textit{photodiode} di bantalan jari menghadap ke atas, keduanya sejajar di ruas jari paling ujung. CH1 dipasang di jari telunjuk tangan kanan dan CH2 di ibu jari kaki kanan. Sensor dijepit tidak terlalu kencang supaya aliran darah tidak terhambat, lalu penjepitnya dililit kertas hitam sampai tertutup semua agar cahaya ruangan tidak masuk. Selama perekaman subjek duduk tenang di lantai, dan tangan serta kaki tidak digerakkan. Susunan pengukurannya dapat dilihat pada Gambar~\ref{fig:foto}.

Panjang lintasan diukur memakai pita ukur di permukaan tubuh. $L_\mathrm{tangan}$ diukur dari takik suprasternal ke bahu, lalu menyusuri lengan sampai ujung jari telunjuk. $L_\mathrm{kaki}$ diukur dari takik suprasternal lewat bagian depan tubuh ke lipat paha, lalu menyusuri tungkai sampai ujung ibu jari kaki. Dari pengukuran ini didapat $\Delta L = L_\mathrm{kaki} - L_\mathrm{tangan} = 60$~cm, yang kemudian dimasukkan ke ESP32 dengan perintah \texttt{L60}.

""" + fig('../figures/gbr2_1_foto_setup.jpg', 0.6, 'Setup pengukuran: sensor CH1 di jari tangan dan CH2 di ibu jari kaki (penjepitnya dililit kertas hitam), rangkaian pengondisi sinyal dan ESP32 di \\textit{breadboard}, serta laptop yang menampilkan Serial Plotter', 'fig:foto', 'Setup pengukuran PWV pada subjek', pos='H') + r"""\section{Akuisisi Data}\label{sec:akuisisi}

ESP32 membaca GPIO34 dan GPIO35 (ADC1) dengan resolusi 12 bit dan atenuasi 11~dB \cite{espressif_esp32}. Pencuplikan dijadwalkan setiap 2000~$\mu$s (500~Hz) memakai penghitung \texttt{micros()}. Kedua kanal dibaca bergantian, jadi ada selisih waktu baca beberapa puluh mikrodetik. Selisih ini jauh lebih kecil dari periode cuplik dan ikut terkoreksi pada uji K3. Begitu program berjalan, ESP32 juga mengeluarkan PWM 20~kHz dengan \textit{duty cycle} 50\,\% di GPIO25 untuk menggerakkan \textit{charge pump}.

\section{Ekstraksi Fitur dan Perhitungan TDOA}\label{sec:algoritma}

""" + fig('../figures/gbr2_2_algoritma_esp32.png', 0.85, 'Diagram alir algoritma pengolahan sinyal di ESP32', 'fig:algoritma') + r"""Alur pengolahan sinyal di ESP32 ditunjukkan pada Gambar~\ref{fig:algoritma}. Setiap sampel langsung difilter dengan \textit{biquad} lolos-tinggi 0,5~Hz dan lolos-rendah 10~Hz. Filter ini kausal sehingga menambah tunda fasa, tetapi karena koefisien kedua kanal sama, tundanya ikut hilang pada $\Delta t$. Kaki gelombang dicari secara \textit{streaming}. Turunan sinyal dibandingkan dengan ambang 0,5 kali turunan maksimum terakhir, dengan masa refrakter 0,33~s. Selain itu, amplitudo denyut harus minimal 0,5 kali amplitudo rata-rata supaya \textit{noise} tidak ikut terdeteksi. Pada setiap fase naik dicari titik dengan kemiringan terbesar dalam jendela 250~ms dan titik lembah sebelumnya dalam jendela 300~ms. Waktu kaki kemudian dihitung dengan metode perpotongan tangen \cite{chiu1991}:
\begin{equation}
t_\mathrm{foot} = t_\mathrm{maks} - \frac{y_\mathrm{maks} - y_\mathrm{lembah}}{\mathrm{kemiringan}_\mathrm{maks}}
\label{eq:tangen}
\end{equation}

Dengan metode ini waktu kaki bisa diperkirakan lebih halus dari satu periode cuplik (sub-sampel). Setiap kaki CH2 dipasangkan dengan kaki CH1 terdekat yang belum dipakai, dalam jendela $-50$ sampai 400~ms. ESP32 menyimpan 15 nilai $\Delta t$ terakhir. Nilai yang berjarak lebih dari $3 \times 1{,}4826 \times \mathrm{MAD}$ dari median dibuang \cite{leys2013}, kemudian median dari nilai yang tersisa dikurangi bias K3. PWV dihitung dengan Persamaan~(\ref{eq:pwv}); jika $\Delta L$ dalam cm dan $\Delta t$ dalam ms, rumusnya menjadi $\mathrm{PWV} = 10\,\Delta L/\Delta t$ (m/s). HR dihitung dari median delapan interval antarkaki CH1 terakhir yang berada di rentang 0,33--2~s, yaitu $\mathrm{HR} = 60/\mathrm{RR}$.

\section{Desain Antarmuka}\label{sec:antarmuka}

Untuk antarmuka dipakai Serial Monitor dan Serial Plotter bawaan Arduino IDE pada 115200 baud, jadi tidak perlu menginstal program lain di laptop. Pada mode monitor, setiap denyut yang berhasil dipasangkan dicetak dalam satu baris berisi nomor denyut, $\Delta t$ denyut itu, $\Delta t$ median $\pm$ simpangan baku dengan jumlah nilai yang lolos saringan, PWV, dan HR. Pada mode plotter, sinyal kedua kanal yang sudah difilter dikirim pada 100~Hz untuk melihat kualitas gelombang. Nilai $\Delta L$ dan bias K3 disimpan di memori \textit{flash} (NVS) ESP32 sehingga tidak hilang ketika alat dimatikan. Daftar perintah yang bisa diketik ada pada Tabel~\ref{tab:perintah}.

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

Di repositori proyek juga ada program GUI berbasis Python sebagai alternatif tampilan, tetapi semua pengukuran di laporan ini dibaca dari Serial Monitor.

\section{Prosedur Kalibrasi dan Pengujian}\label{sec:prosedur}

""" + table('Daftar uji kalibrasi dan pengujian', 'tab:uji', '|p{0.9cm}|p{2.6cm}|X|p{3.2cm}|', [
    ['Kode', 'Uji', 'Metode', 'Status'],
    ['K1', 'ADC $\\rightarrow$ tegangan', 'Tegangan DC acuan diukur multimeter', 'Tidak dilakukan'],
    ['K2', 'Laju cuplik', 'Hitung sampel per 60 s', 'Tidak dilakukan; laju dijaga timer \\texttt{micros()}'],
    ['K3', 'Bias antarkanal', 'Kedua sensor di dua jari tangan bersebelahan ($\\Delta t \\approx 0$), 30 s', 'Dilakukan, 5 kali'],
    ['K4', '$\\Delta t$ terprogram', 'Sinyal sintetis dengan $\\Delta t$ 50--200 ms', 'Simulasi algoritma'],
    ['K5', 'Jarak $\\Delta L$', 'Pita ukur pada permukaan tubuh', 'Dilakukan'],
    ['K6', '\\textit{Repeatability} dan respons fisiologis', '10 rekaman istirahat dan 10 rekaman setelah 20 kali \\textit{squat}', 'Dilakukan'],
    ['K7', 'Ketahanan', 'Variasi cahaya, napas, gerak', 'Tidak dilakukan']]) + r"""\textbf{K3.} Kedua sensor dipasang di jari telunjuk dan jari tengah pada tangan yang sama, sehingga gelombang pulsa sampai hampir bersamaan. Setelah perintah \texttt{k} diketik, ESP32 mengumpulkan $\Delta t$ selama 30~s dan menyimpan mediannya sebagai bias. Uji ini diulang lima kali, dan bias dari percobaan terakhir yang disimpan untuk pengukuran berikutnya.

\textbf{K6.} Setelah K3 selesai, CH2 dipindah ke ibu jari kaki dan $\Delta L$ diisi 60~cm. Untuk kondisi istirahat, subjek duduk tenang kurang lebih 5 menit, lalu diambil 10 rekaman. Tiap rekaman diawali dengan menekan tombol EN untuk mengosongkan \textit{buffer} $\Delta t$, ditunggu sekitar 30~s, lalu baris terakhir Serial Monitor ($\Delta t$ median, SD, PWV, HR) dicatat. Untuk kondisi setelah aktivitas, subjek melakukan 20 kali \textit{squat}, lalu duduk dan direkam dengan cara yang sama selama masa pemulihan (S1--S10). Jeda antarrekaman sekitar 3 menit.

""" + r"""Data diolah dengan Python (NumPy/SciPy \cite{virtanen2020}), meliputi rata-rata, simpangan baku (SD), koefisien variasi (CV = SD/rata-rata), uji-t Welch untuk membandingkan kondisi istirahat dan setelah \textit{squat}, serta regresi linear PWV terhadap HR. Uji K4 dilakukan lewat simulasi karena tidak tersedia pembangkit dua pulsa. Sinyal PPG sintetis \cite{millasseau2006} dengan $\Delta t$ yang sudah diketahui dimasukkan ke model rangkaian dan algoritma.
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
\item Pindahkan CH2 ke ibu jari kaki, tutup penjepit kedua sensor dengan kertas hitam, lalu ketik \texttt{L60} ($\Delta L$ dalam cm).
\item Subjek duduk diam. Tunggu sekitar 30~s hingga $\Delta t$ median stabil, lalu baca $\Delta t$, PWV, dan HR.
\item Ketik \texttt{p} dan buka Serial Plotter untuk memeriksa bentuk gelombang bila nilai tidak stabil.
\end{enumerate}

\section{Hasil Kalibrasi}\label{sec:kalibrasi}
\subsection{Bias Antarkanal (K3)}\label{sec:k3}

""" + table('Hasil uji bias antarkanal K3', 'tab:k3', '|X|X|X|X|', k3rows) \
    + fig('../figures/gbr3_1_k3_bias.png', 0.6, 'Bias $\\Delta t$ pada lima percobaan K3 (batang galat = SD dalam 30 s)', 'fig:k3') + \
    f"""Hasil K3 ditunjukkan pada Tabel~\\ref{{tab:k3}} dan Gambar~\\ref{{fig:k3}}. Rata-rata bias antarkanal adalah {n(K3['bias']['mean'],2)} $\\pm$ {n(K3['bias']['sd'],2)}~ms. Nilai ini kecil dibanding $\\Delta t$ saat pengukuran (sekitar 90~ms), yaitu kurang dari 1\\,\\%, dan juga jauh lebih kecil dari perkiraan selisih tunda grup akibat toleransi komponen pada Subbab~\\ref{{sec:bode}}. Kemungkinan penyebabnya, posisi kaki gelombang lebih banyak ditentukan oleh komponen frekuensi tinggi pada fase naik, dan nilai komponen kedua kanal sama. Dalam 30~s terdeteksi {n(K3['n']['min'],0)}--{n(K3['n']['max'],0)} pasangan denyut. Jumlah ini sesuai dengan denyut jantung sekitar 75--80~bpm, jadi hampir semua denyut berhasil dideteksi dan dipasangkan. Bias dari percobaan terakhir ({n(K3['terakhir'],2)}~ms) tersimpan di ESP32 dan otomatis dikurangkan saat pengukuran K6.

Pada uji coba awal, K3 sempat menghasilkan bias 200--238~ms dengan SD sekitar 100~ms, dan HR terbaca sekitar 150~bpm. Untuk dua jari yang bersebelahan nilai ini tidak masuk akal dan menandakan \\textit{{noise}} ikut terbaca sebagai denyut. Perbaikan yang dilakukan ada dua. Pertama, penjepit sensor dililit kertas hitam sampai tertutup semua agar cahaya ruangan tidak masuk. Kedua, kabel GND yang longgar dipasang ulang dengan kencang. Data uji awal tidak dipakai, bias direset dengan perintah \\texttt{{b0}}, lalu K3 diulang setelah gelombang di Serial Plotter terlihat teratur.

""" + r"""\subsection{Panjang Lintasan (K5)}\label{sec:k5}

Dari pengukuran dengan pita ukur didapat $\Delta L = 60$~cm. Pada pengukuran ini yang dicatat hanya nilai $\Delta L$, sedangkan $L_\mathrm{tangan}$ dan $L_\mathrm{kaki}$ tidak dicatat terpisah. Ketelitian pita ukur ditambah variasi penentuan titik anatomi diperkirakan $\pm$0,5~cm, atau $\pm$0,8\,\% dari $\Delta L$.

""" + r"""\subsection{Verifikasi Algoritma $\Delta t$ dengan Simulasi (K4)}\label{sec:k4}

""" + table('Hasil uji $\\Delta t$ terprogram dengan sinyal sintetis (simulasi, 5 ulangan)', 'tab:k4', '|X|X|X|X|', k4rows) \
    + fig('../figures/gbr3_2_linearitas_k4.png', 0.55, 'Linearitas pengukuran $\\Delta t$ (simulasi K4)', 'fig:k4') + \
    f"""Hasil simulasi K4 ditunjukkan pada Tabel~\\ref{{tab:k4}} dan Gambar~\\ref{{fig:k4}}. Pada rentang 50--200~ms, galat $\\Delta t$ di bawah 1\\,\\% dengan simpangan baku $\\leq$ {n(max(r['sd'] for r in K4['rows']),1)}~ms, kemiringan regresi {n(K4['slope'],4)}, dan $R^2$ = {n(K4['r2'],5)}. Hal ini menunjukkan bahwa metode perpotongan tangen dapat mengukur lebih teliti dari periode cuplik 2~ms. Perlu dicatat bahwa K4 memakai sinyal sintetis, jadi yang diverifikasi baru algoritmanya, belum rangkaian fisiknya.

\\section{{Hasil Pengukuran PWV (K6)}}\\label{{sec:k6}}

""" + table('Data pengukuran K6, $\\Delta L$ = 60 cm', 'tab:k6', '|p{1.1cm}|X|p{2.1cm}|p{1.8cm}|p{1.6cm}|p{1.4cm}|', k6rows, size='\\footnotesize') \
    + table('Ringkasan statistik K6 (rata-rata $\\pm$ SD, $n$ = 10 per kondisi)', 'tab:k6ringkas', '|p{2.6cm}|X|X|p{1.7cm}|p{2.9cm}|', sumrows, size='\\footnotesize') \
    + fig('../figures/gbr3_2_istirahat_squat.png', 0.98, '$\\Delta t$, PWV, dan HR pada kondisi istirahat dan setelah \\textit{squat} (titik = rekaman, kotak = rata-rata $\\pm$ SD)', 'fig:k6', '$\\Delta t$, PWV, dan HR pada kondisi istirahat dan setelah \\textit{squat}') + \
    f"""Seluruh data K6 dan ringkasannya ada pada Tabel~\\ref{{tab:k6}}, Tabel~\\ref{{tab:k6ringkas}}, dan Gambar~\\ref{{fig:k6}}. Saat istirahat, PWV jari tangan--kaki sebesar {n(RS['pwv_m_s']['mean'],2)} $\\pm$ {n(RS['pwv_m_s']['sd'],2)}~m/s dengan CV {n(RS['pwv_m_s']['cv'])}\\,\\%. CV di bawah 5\\,\\% menandakan hasil pengukuran berulang cukup konsisten. Nilainya berkisar {n(RS['pwv_m_s']['min'],2)}--{n(RS['pwv_m_s']['max'],2)}~m/s, masih dalam orde PWV arteri perifer pada dewasa muda. Nilai ini tidak bisa langsung dibandingkan dengan acuan PWV karotis--femoralis \\cite{{vanbortel2012,rvasc2010}} karena lintasannya berbeda.

Setelah 20 kali \\textit{{squat}}, $\\Delta t$ turun {n(abs(DDT['persen']))}\\,\\% sehingga PWV naik {n(DPWV['persen'])}\\,\\% menjadi {n(SQ['pwv_m_s']['mean'],2)} $\\pm$ {n(SQ['pwv_m_s']['sd'],2)}~m/s, dan HR naik {n(DHR['persen'])}\\,\\%. Perbedaan kedua kondisi signifikan secara statistik ($p$ {pv(DPWV['p'])}). Arah perubahan ini sesuai dengan teori. Aktivitas fisik menaikkan tekanan darah dan denyut jantung. Tekanan dalam arteri yang lebih tinggi membuat dinding arteri bekerja di bagian kurva tekanan--diameter yang lebih kaku, sehingga gelombang merambat lebih cepat dan waktu transitnya memendek \\cite{{rvasc2010,mukkamala2015}}. SD $\\Delta t$ per rekaman juga lebih besar setelah \\textit{{squat}} ({n(SQ['sd_ms']['mean'],2)}~ms dibanding {n(RS['sd_ms']['mean'],2)}~ms). Hal ini wajar karena sirkulasi darah belum kembali stabil.

\\section{{Hubungan PWV dan Denyut Jantung}}\\label{{sec:pwvhr}}

""" + fig('../figures/gbr3_3_pwv_hr.png', 0.6, 'PWV terhadap HR untuk seluruh 20 rekaman K6', 'fig:pwvhr') \
    + fig('../figures/gbr3_4_urutan.png', 0.88, 'PWV dan HR menurut urutan rekaman', 'fig:urutan') + \
    f"""Regresi linear dari seluruh rekaman (Gambar~\\ref{{fig:pwvhr}}) menghasilkan $\\mathrm{{PWV}} = {n(REG['slope'],4)}\\,\\mathrm{{HR}} + {n(REG['intercept'],2)}$ dengan $r$ = {n(REG['r'],3)} ($p$ {pv(REG['p'])}). Dengan kata lain, PWV naik sekitar {n(REG['slope']*10,2)}~m/s setiap HR naik 10~bpm. Pada rekaman setelah \\textit{{squat}}, PWV dan HR sama-sama turun selama pemulihan ($r$ = {n(REGS['r'],3)}). Gambar~\\ref{{fig:urutan}} memperlihatkan pola yang sama pada S1--S5 dan S6--S10, yaitu PWV paling tinggi sesaat setelah \\textit{{squat}} lalu turun mendekati nilai istirahat seiring HR yang menurun.

Pengaruh HR terhadap PWV sudah dikenal sebagai faktor pengganggu (\\textit{{confounder}}) dalam pengukuran kekakuan arteri \\cite{{lantelme2002}}. Setelah aktivitas, HR naik dan biasanya tekanan darah juga ikut naik. Tekanan darah tidak diukur pada percobaan ini, sehingga tidak bisa dipisahkan berapa bagian kenaikan PWV yang disebabkan oleh HR dan berapa yang disebabkan oleh tekanan darah. Jadi, untuk menilai kekakuan arteri, PWV sebaiknya diukur saat istirahat dan nilai HR dicantumkan bersama hasilnya.

\\section{{Tampilan Antarmuka}}\\label{{sec:tampilan}}

Saat pengukuran, Serial Monitor mencetak satu baris setiap ada denyut yang berhasil dipasangkan, dengan format seperti pada Subbab~\\ref{{sec:antarmuka}}. Nilai pada Tabel~\\ref{{tab:k6}} diambil dari baris terakhir setelah kurang lebih 30~s, ketika \\textit{{buffer}} 15 nilai $\\Delta t$ sudah penuh dan mediannya stabil. Serial Plotter dipakai untuk mengecek kualitas sinyal sebelum merekam. Sinyal yang baik terlihat teratur, kira-kira satu gelombang per detik di kedua kanal, dan fase naik CH2 (ibu jari kaki) muncul sedikit setelah CH1 (jari tangan). Tampilan kedua antarmuka saat pengukuran dapat dilihat di video demo (bagian Link Video Demo dan Kode).

Gambar~\\ref{{fig:monitor}} dan Gambar~\\ref{{fig:plotter}} adalah tangkapan layar yang diambil saat uji coba awal, sebelum sensor diperbaiki. Kedua gambar ini hanya dimaksudkan untuk menunjukkan bentuk tampilan antarmuka dan tidak dipakai sebagai data hasil. Pada Gambar~\\ref{{fig:monitor}} terlihat bias K3 sekitar 200~ms dan $\\Delta t$ per denyut yang berganti tanda dari baris ke baris. Pada Gambar~\\ref{{fig:plotter}}, sinyal pertama (biru) belum membentuk gelombang PPG yang teratur, sedangkan sinyal kedua (oranye) masih berupa garis datar. Keduanya menandakan sinyal yang belum baik, seperti yang dibahas pada Subbab~\\ref{{sec:k3}}.

""" + fig('../figures/gbr3_5_serial_monitor_ujicoba.jpg', 0.8, 'Tampilan Serial Monitor pada uji coba awal (sebelum perbaikan sensor): pesan pembuka, hasil K3 yang belum valid, dan baris per denyut berisi $\\Delta t$ sekarang serta $\\Delta t$ median $\\pm$ SD', 'fig:monitor', 'Tampilan Serial Monitor pada uji coba awal') + fig('../figures/gbr3_6_serial_plotter_ujicoba.jpg', 0.6, 'Tampilan Serial Plotter pada uji coba awal (sebelum perbaikan sensor): sinyal pertama belum teratur dan sinyal kedua masih datar', 'fig:plotter', 'Tampilan Serial Plotter pada uji coba awal') + r"""\section{Uji Ketahanan (K7)}\label{sec:k7}

Uji ketahanan terhadap perubahan cahaya ruangan, napas, dan gerakan tidak sempat dilakukan. Dari pengalaman selama uji coba, sistem ini cukup sensitif terhadap cahaya luar dan cara pemasangan sensor. Jika penjepit tidak tertutup kertas hitam, LED tidak sejajar, atau ada sambungan yang longgar, \textit{noise} ikut terbaca sebagai denyut sehingga HR terlalu tinggi dan $\Delta t$ tidak stabil, seperti pada uji K3 awal (Subbab~\ref{sec:k3}). Penolakan \textit{outlier} dengan MAD dapat membuang denyut yang terkena artefak, tetapi tidak banyak membantu kalau sinyalnya sendiri sudah didominasi \textit{noise}. Uji K7 secara kuantitatif disarankan untuk pengembangan selanjutnya (Subbab~\ref{sec:saran}).
"""

# ======================================================= BAB IV
b4 = r"""\chapter{ANALISIS KERJA DAN LIMITASI SISTEM}\label{bab:analisis}
\section{Analisis Kinerja Sistem}\label{sec:kinerja}

Ketidakpastian PWV untuk satu rekaman diperkirakan dari tiga sumber utama yang dianggap saling bebas, lalu digabung dengan akar jumlah kuadrat:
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
    f"""Dari Persamaan~(\\ref{{eq:ketidakpastian}}) dan Tabel~\\ref{{tab:ketidakpastian}}, ketidakpastian gabungan alat sekitar {n(u_rel,1)}\\,\\% ($\\pm${n(u_pwv,2)}~m/s). Nilai ini lebih kecil dari CV pengukuran berulang saat istirahat ({n(RS['pwv_m_s']['cv'])}\\,\\%), sehingga variasi antarrekaman lebih banyak disebabkan oleh variasi fisiologis (HR, tekanan darah, napas) daripada oleh keterbatasan alat. Resolusi waktu 2~ms juga tidak menjadi batasan karena kaki gelombang diinterpolasi sub-sampel (Subbab~\\ref{{sec:k4}}), dan bias antarkanal sebesar {n(K3['bias']['mean'],2)}~ms sudah dikoreksi.

Saat data dicek ulang, PWV yang tercatat selalu sekitar 0,3\\,\\% lebih besar dibanding $10\\,\\Delta L/\\Delta t$ median yang tercatat, atau setara dengan $\\Delta L$ efektif {n(RS['dL_efektif']['mean'],1)}~cm. Kemungkinan ini terjadi karena $\\Delta t$ dan PWV dicatat dari baris Serial Monitor yang berbeda, atau karena pembulatan $\\Delta L$. Selisihnya jauh di bawah ketidakpastian $\\Delta L$ sehingga tidak mengubah kesimpulan, tetapi ke depannya semua nilai sebaiknya dicatat dari baris yang sama.

Catu tanpa baterai terbukti dapat menjalankan TL082 dari port USB. Kekurangannya, ayunan keluaran op-amp dibatasi oleh catu sekitar 7~V dan bergantung pada tegangan USB laptop. Kalau sinyal terlalu besar, keluaran tahap 1 bisa jenuh di dekat rel +5~V.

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
\\item Setelah \\textit{{squat}}, PWV naik 12,9\\,\\% menjadi 7,50 $\\pm$ 0,29~m/s ($p < 0{{,}}001$) bersamaan dengan kenaikan HR, dan PWV berkorelasi kuat dengan HR ($r = 0{{,}}981$). Karena itu PWV sebaiknya diukur saat istirahat dan dilaporkan bersama nilai HR.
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
