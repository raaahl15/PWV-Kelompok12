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


# ======================================================= NILAI
# Teks ditulis sebagai raw string dengan penanda <<nama>>, lalu diisi angka lewat T().
V = {
    'gain_db': n(B['gain_mid_db']), 'gain': n(B['gain_mid']), 'flo': n(B['f_low'], 2), 'fhi': n(B['f_high']),
    'gd': n(B['gd_1p2_ms']), 'mm_sd': n(B['mismatch_sd_ms']), 'mm_p95': n(B['mismatch_p95_ms']),
    'k3m': n(K3['bias']['mean'], 2), 'k3s': n(K3['bias']['sd'], 2), 'k3nmin': n(K3['n']['min'], 0),
    'k3nmax': n(K3['n']['max'], 0), 'k3last': n(K3['terakhir'], 2),
    'k4sd': n(max(r['sd'] for r in K4['rows']), 1), 'k4slope': n(K4['slope'], 4), 'k4r2': n(K4['r2'], 5),
    'rpwv': n(RS['pwv_m_s']['mean'], 2), 'rpwvsd': n(RS['pwv_m_s']['sd'], 2), 'rcv': n(RS['pwv_m_s']['cv']),
    'spwv': n(SQ['pwv_m_s']['mean'], 2), 'spwvsd': n(SQ['pwv_m_s']['sd'], 2),
    'ddt': n(abs(DDT['persen'])), 'dpwv': n(DPWV['persen']), 'dhr': n(DHR['persen']), 'ppwv': pv(DPWV['p']),
    'rslope': n(REG['slope'], 4), 'rint': n(REG['intercept'], 2), 'rr': n(REG['r'], 3), 'rp': pv(REG['p']),
    'r10': n(REG['slope'] * 10, 2), 'rrs': n(REGS['r'], 3),
    'urel': n(u_rel, 1), 'upwv': n(u_pwv, 2), 'dleff': n(RS['dL_efektif']['mean'], 1),
}


def T(s):
    for k, v in V.items():
        s = s.replace(f'<<{k}>>', v)
    assert '<<' not in s, s[s.index('<<'):s.index('<<') + 20]
    return s


# ======================================================= BAB I
b1 = T(r"""\chapter{DESKRIPSI SISTEM DAN DASAR PERANCANGAN}\label{bab:sistem}
\section{Prinsip Pengukuran PWV}\label{sec:prinsip}

Kekakuan arteri bertambah seiring usia, hipertensi, dan diabetes, dan terbukti menjadi prediktor kejadian kardiovaskular yang tidak bergantung pada faktor risiko lain \cite{laurent2006,vlachopoulos2010}. Kekakuan ini biasa dinilai dari kecepatan gelombang pulsa (\textit{pulse wave velocity}, PWV): semakin kaku arteri, semakin cepat gelombang tekanan merambat. Acuan klinisnya adalah PWV karotis--femoralis \cite{vanbortel2012,rvasc2010} yang membutuhkan tonometri, sehingga dikembangkan metode perifer yang lebih praktis \cite{yamashina2002}.

Pada proyek ini PWV diukur dengan dua sensor fotopletismografi (PPG) \cite{allen2007,elgendi2012}, yaitu CH1 di jari telunjuk tangan dan CH2 di ibu jari kaki. Gelombang pulsa sampai di jari tangan lebih dulu karena lintasannya lebih pendek, sehingga
\begin{equation}
\mathrm{PWV} = \frac{\Delta L}{\Delta t} = \frac{L_\mathrm{kaki} - L_\mathrm{tangan}}{t_\mathrm{foot,CH2} - t_\mathrm{foot,CH1}}
\label{eq:pwv}
\end{equation}
dengan $L$ jarak permukaan tubuh dari takik suprasternal ke sensor dan $t_\mathrm{foot}$ waktu kaki (\textit{foot}) gelombang. Kaki gelombang dipakai sebagai acuan karena paling sedikit terpengaruh gelombang pantul \cite{chiu1991}. PWV juga dipengaruhi tekanan darah dan denyut jantung \cite{lantelme2002}, jadi alat ini sekaligus menampilkan denyut jantung (HR).

\section{Blok Diagram Sistem}\label{sec:blok}

""" + fig('../figures/gbr1_1_blok_diagram_v2c.png', 0.78, 'Blok diagram sistem pengukur PWV 2 titik', 'fig:blok') + r"""Setiap kanal pada Gambar~\ref{fig:blok} berisi LED IR dan \textit{photodiode}, penguat transimpedansi (TIA), filter \textit{band-pass} aktif, dan penggeser level ke rentang ADC. Kedua kanal dibuat identik supaya tunda rangkaiannya sama dan hilang pada $\Delta t$. ESP32 mencuplik kedua kanal pada 500~Hz, memfilter sinyal, mendeteksi kaki gelombang, lalu menghitung $\Delta t$, PWV, dan HR. Hasilnya ditampilkan di Serial Monitor dan Serial Plotter Arduino IDE, sedangkan $\Delta L$ dan perintah kalibrasi diketik dari laptop. Semua catu diambil dari port USB laptop tanpa baterai.

\section{Spesifikasi Sensor dan Sistem}\label{sec:spek}

Spesifikasi kedua kanal dirangkum pada Tabel~\ref{tab:spek}.

""" + table('Spesifikasi sensor dan sistem akuisisi', 'tab:spek', '|p{2.3cm}|X|X|', [
    ['Parameter', 'Nilai', 'Alasan/keterangan'],
    ['Sumber cahaya', 'LED IR 5 mm, 940 nm, $\\approx$17 mA (220 $\\Omega$)', 'Menembus jaringan lebih dalam dari cahaya tampak \\cite{allen2007}'],
    ['Detektor', '\\textit{Photodiode} 5 mm peka IR, mode fotovoltaik', 'Tanpa bias agar \\textit{noise} rendah'],
    ['Konfigurasi', 'Transmisif: LED di atas kuku, \\textit{photodiode} di bantalan jari', 'Sinyal AC lebih besar dari mode reflektif'],
    ['Penguat', 'TL082 (JFET), 1 IC per kanal', 'Impedansi masukan tinggi untuk TIA \\cite{ti_tl082}'],
    ['Catu', '+5 V (VIN USB), $\\approx-2$ V \\textit{charge pump}, VREF 1,65 V', 'Tanpa baterai'],
    ['ADC', 'ESP32 ADC1 12 bit, GPIO34/35, 500 Hz', 'Resolusi 2 ms, kaki diinterpolasi sub-sampel \\cite{espressif_esp32}'],
    ['Antarmuka', 'Serial USB 115200 baud', 'Serial Monitor dan Serial Plotter']], size='\\footnotesize') + r"""\section{\textit{Detailed Engineering Design} (DED) Rangkaian}\label{sec:ded}

Tahap 1 adalah TIA. \textit{Photodiode} tanpa bias (katoda ke masukan \textit{inverting}, anoda ke VREF) menghasilkan $V = V_\mathrm{REF} + I_\mathrm{pd} R_\mathrm{f1}$, dan $C_\mathrm{f1}$ membatasi pita atas sekaligus menjaga kestabilan \cite{webster2010}. Tahap 2 terdiri dari filter lolos-tinggi pasif $C_\mathrm{in}$--$R_\mathrm{b}$ yang membuang komponen DC dan sebagian fluktuasi napas, lalu penguat \textit{non-inverting} dengan $R_\mathrm{f2} \parallel C_\mathrm{f2}$ sebagai filter lolos-rendah. Tahap 3 menggeser sinyal ke 1,65~V lewat kapasitor kopling dan pembagi tegangan, dengan dua dioda 1N4148 sebagai pelindung ADC. Nilai komponennya ditunjukkan pada Tabel~\ref{tab:komponen} dan skematiknya pada Gambar~\ref{fig:skematik}.

TL082 dicatu +5~V dari VIN dan sekitar $-2$~V dari \textit{charge pump} yang digerakkan PWM 20~kHz dari GPIO25. Masukan op-amp JFET tidak boleh mendekati rel negatifnya \cite{ti_tl082}, jadi semua titik acuan masukan dipindah dari \textit{ground} ke VREF 1,65~V (pembagi 1~k$\Omega$/1~k$\Omega$ dari 3,3~V). Catu total sekitar 7~V ini di bawah kondisi uji \textit{datasheet}, sehingga tegangan rel selalu dicek dengan multimeter sebelum pengukuran. Rangkaian catu ada pada Lampiran~\ref{lamp:pendukung}.

""" + table('Perhitungan komponen pengondisi sinyal (per kanal) dan catu', 'tab:komponen', '|p{2.0cm}|X|X|p{2.1cm}|', [
    ['Tahap', 'Komponen', 'Perhitungan', 'Hasil'],
    ['1. TIA', '$R_\\mathrm{f1}$ = 100 k$\\Omega$, $C_\\mathrm{f1}$ = 100 nF', '$f_c = 1/(2\\pi R_\\mathrm{f1} C_\\mathrm{f1})$', '15,9 Hz'],
    ['2. HPF pasif', '$C_\\mathrm{in}$ = 10 $\\mu$F, $R_\\mathrm{b}$ = 100 k$\\Omega$', '$f_c = 1/(2\\pi C_\\mathrm{in} R_\\mathrm{b})$', '0,16 Hz'],
    ['2. Penguat', '$R_\\mathrm{f2}$ = 100 k$\\Omega$, $R_\\mathrm{g}$ = 1 k$\\Omega$', '$A = 1 + R_\\mathrm{f2}/R_\\mathrm{g}$', '101 (40,1 dB)'],
    ['2. LPF', '$R_\\mathrm{f2}$ = 100 k$\\Omega$, $C_\\mathrm{f2}$ = 100 nF', '$f_c = 1/(2\\pi R_\\mathrm{f2} C_\\mathrm{f2})$', '15,9 Hz'],
    ['3. Kopling', '$C_\\mathrm{c}$ = 10 $\\mu$F, 100 k$\\Omega \\parallel$ 100 k$\\Omega$', '$f_c = 1/(2\\pi C_\\mathrm{c} \\cdot 50\\ \\mathrm{k}\\Omega)$', '0,32 Hz'],
    ['VREF', '1 k$\\Omega$ / 1 k$\\Omega$ dari 3,3 V', '$V = 3{,}3/2$', '1,65 V'],
    ['\\textit{Charge pump}', '2$\\times$10 $\\mu$F, 2$\\times$1N4148, PWM 20 kHz', '$V_\\mathrm{NEG} \\approx -(3{,}3 - 2V_D)$', '$\\approx -2{,}1$ V']], size='\\footnotesize') \
    + fig('../../hardware/schematic/PPG_1kanal_v2c.png', 0.62, 'Skematik satu kanal (CH2 identik, keluaran ke GPIO35)', 'fig:skematik') \
    + r"""Simulasi fungsi alih (Gambar~\ref{fig:bode} di Lampiran~\ref{lamp:pendukung}) memberi penguatan pita tengah <<gain_db>>~dB ($\times$<<gain>>) dengan pita $-3$~dB <<flo>>--<<fhi>>~Hz, sudah mencakup frekuensi denyut jantung 0,8--3~Hz. Tunda grup pada 1,2~Hz sebesar <<gd>>~ms. Dengan toleransi resistor $\pm$5\,\%, kapasitor keramik $\pm$10\,\%, dan elektrolit $\pm$20\,\%, selisih tunda kedua kanal memiliki simpangan baku <<mm_sd>>~ms (95\,\% kasus $\leq$ <<mm_p95>>~ms), jadi bias antarkanal perlu diukur (uji K3) lalu dikoreksi.
""")

# ======================================================= BAB II
b2 = T(r"""\chapter{METODOLOGI}\label{bab:metode}
\section{Subjek, Setup, dan Penempatan Sensor}\label{sec:setup}

Pengukuran dilakukan pada 15 Desember 2026 dengan satu subjek sehat (anggota kelompok). Sensor dipasang transmisif di ruas jari paling ujung, yaitu CH1 di telunjuk tangan kanan dan CH2 di ibu jari kaki kanan. Penjepit sensor dililit kertas hitam sampai tertutup agar cahaya ruangan tidak masuk, dan subjek duduk tenang di lantai selama perekaman (Gambar~\ref{fig:foto}). $\Delta L$ diukur dengan pita ukur di permukaan tubuh: $L_\mathrm{tangan}$ dari takik suprasternal lewat bahu ke ujung telunjuk, dan $L_\mathrm{kaki}$ dari takik suprasternal lewat lipat paha ke ujung ibu jari kaki. Hasilnya $\Delta L = 60$~cm, yang dimasukkan ke ESP32 dengan perintah \texttt{L60}.

""" + fig('../figures/gbr2_1_foto_setup.jpg', 0.34, 'Setup pengukuran: CH1 di jari tangan, CH2 di ibu jari kaki (penjepit dililit kertas hitam), rangkaian dan ESP32 di \\textit{breadboard}, serta laptop dengan Serial Plotter', 'fig:foto', 'Setup pengukuran PWV pada subjek') + r"""\section{Akuisisi Data dan Ekstraksi Fitur}\label{sec:algoritma}

ESP32 membaca GPIO34 dan GPIO35 (ADC1, 12 bit, atenuasi 11~dB) setiap 2000~$\mu$s berbasis \texttt{micros()}. Selisih waktu baca antarkanal hanya puluhan mikrodetik dan ikut terkoreksi oleh K3. Alur pengolahan ditunjukkan pada Gambar~\ref{fig:algoritma}. Setiap sampel difilter \textit{biquad} lolos-tinggi 0,5~Hz dan lolos-rendah 10~Hz; tunda fasa filter sama di kedua kanal sehingga hilang pada $\Delta t$. Fase naik dideteksi saat turunan sinyal melewati 0,5 kali turunan maksimum terakhir, dengan masa refrakter 0,33~s dan syarat amplitudo minimal 0,5 kali amplitudo rata-rata. Waktu kaki dihitung dengan metode perpotongan tangen \cite{chiu1991}:
\begin{equation}
t_\mathrm{foot} = t_\mathrm{maks} - \frac{y_\mathrm{maks} - y_\mathrm{lembah}}{\mathrm{kemiringan}_\mathrm{maks}}
\label{eq:tangen}
\end{equation}
Setiap kaki CH2 dipasangkan dengan kaki CH1 terdekat dalam jendela $-50$ sampai 400~ms. Dari 15 nilai $\Delta t$ terakhir, nilai yang menyimpang lebih dari $3 \times 1{,}4826 \times \mathrm{MAD}$ dari median dibuang \cite{leys2013}. Median sisanya dikurangi bias K3, lalu $\mathrm{PWV} = 10\,\Delta L/\Delta t$ dengan $\Delta L$ dalam cm dan $\Delta t$ dalam ms. HR dihitung dari median delapan interval antarkaki CH1 terakhir.

""" + fig('../figures/gbr2_2_algoritma_esp32.png', 0.56, 'Diagram alir algoritma pengolahan sinyal di ESP32', 'fig:algoritma') + r"""\section{Desain Antarmuka}\label{sec:antarmuka}

Antarmuka memakai Serial Monitor dan Serial Plotter Arduino IDE (115200 baud) dengan perintah papan ketik \texttt{L60} (isi $\Delta L$ dalam cm), \texttt{k} (kalibrasi K3 30~s), \texttt{b0} (reset bias), \texttt{p} (mode plotter), dan \texttt{m} (mode monitor). Pada mode monitor, setiap denyut yang terpasang dicetak satu baris berisi $\Delta t$ denyut itu, $\Delta t$ median $\pm$ SD, PWV, dan HR. Pada mode plotter, sinyal terfilter kedua kanal dikirim pada 100~Hz. $\Delta L$ dan bias disimpan di memori \textit{flash} (NVS) sehingga tidak hilang saat alat dimatikan.

\section{Prosedur Kalibrasi dan Pengujian}\label{sec:prosedur}

""" + table('Daftar uji kalibrasi dan pengujian', 'tab:uji', '|p{0.8cm}|p{2.4cm}|X|p{2.6cm}|', [
    ['Kode', 'Uji', 'Metode', 'Status'],
    ['K1, K2', 'ADC dan laju cuplik', 'Multimeter; hitung sampel per 60 s', 'Tidak dilakukan'],
    ['K3', 'Bias antarkanal', 'Dua sensor di dua jari bersebelahan, 30 s', 'Dilakukan, 5 kali'],
    ['K4', '$\\Delta t$ terprogram', 'Sinyal sintetis $\\Delta t$ 50--200 ms', 'Simulasi'],
    ['K5', 'Jarak $\\Delta L$', 'Pita ukur di permukaan tubuh', 'Dilakukan'],
    ['K6', '\\textit{Repeatability} dan respons fisiologis', '10 rekaman istirahat, 10 rekaman setelah 20 kali \\textit{squat}', 'Dilakukan'],
    ['K7', 'Ketahanan', 'Variasi cahaya, napas, gerak', 'Tidak dilakukan']], size='\\footnotesize') + r"""Pada K3, kedua sensor dipasang di telunjuk dan jari tengah tangan yang sama ($\Delta t \approx 0$), lalu ESP32 menyimpan median $\Delta t$ selama 30~s sebagai bias. Uji diulang lima kali dan bias percobaan terakhir yang dipakai. Pada K6, setelah CH2 dipindah ke ibu jari kaki, subjek duduk tenang sekitar 5 menit lalu diambil 10 rekaman istirahat. Setiap rekaman diawali tombol EN untuk mengosongkan \textit{buffer}, ditunggu 30~s, lalu baris terakhir Serial Monitor dicatat. Setelah 20 kali \textit{squat} diambil 10 rekaman lagi (S1--S10) dengan jeda sekitar 3 menit. Data dianalisis dengan Python \cite{virtanen2020}: rata-rata, SD, CV, uji-t Welch, dan regresi linear PWV terhadap HR. K4 diuji dengan simulasi memakai sinyal PPG sintetis \cite{millasseau2006} karena tidak ada pembangkit dua pulsa.
""")

# ======================================================= BAB III
k3rows = [['Percobaan', 'Bias $\\Delta t$ (ms)', 'SD dalam 30 s (ms)', 'Pasangan denyut ($n$)']]
k3rows += [[r['kode'], n(float(r['dt_ms']), 2), n(float(r['sd_ms']), 2), r['n_k3']] for r in K3['rows']]
k3rows += [['\\textbf{Rata-rata $\\pm$ SD}', f"{n(K3['bias']['mean'],2)} $\\pm$ {n(K3['bias']['sd'],2)}", n(K3['sd_dalam']['mean'], 2), f"{n(K3['n']['mean'],0)} $\\pm$ {n(K3['n']['sd'],1)}"]]
k4rows = [['$\\Delta t$ acuan (ms)', '$\\Delta t$ terukur rata-rata (ms)', 'SD (ms)', 'Galat (\\%)']]
k4rows += [[n(r['ref'], 0), n(r['mean'], 2), n(r['sd'], 2), n(r['err'], 2)] for r in K4['rows']]
sumrows = [['Besaran', 'Istirahat', 'Setelah \\textit{squat}', 'Selisih', 'Uji-t Welch'],
           ['$\\Delta t$ (ms)', f"{n(RS['dt_ms']['mean'])} $\\pm$ {n(RS['dt_ms']['sd'])}", f"{n(SQ['dt_ms']['mean'])} $\\pm$ {n(SQ['dt_ms']['sd'])}", f"{n(DDT['persen'])}\\,\\%", f"$t$ = {n(DDT['t'],2)}; $p$ {pv(DDT['p'])}"],
           ['PWV (m/s)', f"{n(RS['pwv_m_s']['mean'],2)} $\\pm$ {n(RS['pwv_m_s']['sd'],2)}", f"{n(SQ['pwv_m_s']['mean'],2)} $\\pm$ {n(SQ['pwv_m_s']['sd'],2)}", f"+{n(DPWV['persen'])}\\,\\%", f"$t$ = {n(DPWV['t'],2)}; $p$ {pv(DPWV['p'])}"],
           ['CV PWV (\\%)', n(RS['pwv_m_s']['cv']), n(SQ['pwv_m_s']['cv']), '--', '--'],
           ['HR (bpm)', f"{n(RS['hr_bpm']['mean'])} $\\pm$ {n(RS['hr_bpm']['sd'])}", f"{n(SQ['hr_bpm']['mean'])} $\\pm$ {n(SQ['hr_bpm']['sd'])}", f"+{n(DHR['persen'])}\\,\\%", f"$t$ = {n(DHR['t'],2)}; $p$ {pv(DHR['p'])}"]]

b3 = T(r"""\chapter{HASIL DAN PEMBAHASAN}\label{bab:hasil}
\section{Prosedur Pengoperasian Sistem}\label{sec:operasi}

\begin{enumerate}[nosep]
\item Unggah \texttt{pwv\_arduino\_saja.ino} ke ESP32, buka Serial Monitor 115200 baud, lalu cek NEG $\approx -2$~V dan VREF $\approx$ 1,65~V.
\item Pasang kedua sensor di dua jari tangan bersebelahan, ketik \texttt{k}, lalu tunggu sampai muncul \texttt{>> K3 SELESAI}.
\item Pindahkan CH2 ke ibu jari kaki, tutup penjepit dengan kertas hitam, lalu ketik \texttt{L60}.
\item Subjek duduk diam; setelah sekitar 30~s baca $\Delta t$, PWV, dan HR. Bila nilai tidak stabil, ketik \texttt{p} dan periksa gelombang di Serial Plotter.
\end{enumerate}

\section{Hasil Kalibrasi}\label{sec:k3}

""" + r"""Dari lima percobaan K3 (Tabel~\ref{tab:k3} di Lampiran~\ref{lamp:pendukung}), bias antarkanal rata-rata <<k3m>> $\pm$ <<k3s>>~ms, kurang dari 1\,\% dari $\Delta t$ pengukuran (sekitar 90~ms) dan jauh di bawah perkiraan selisih tunda akibat toleransi komponen (Subbab~\ref{sec:ded}). Jumlah pasangan denyut <<k3nmin>>--<<k3nmax>> per 30~s sesuai dengan HR sekitar 75--80~bpm, jadi hampir semua denyut terdeteksi. Bias terakhir (<<k3last>>~ms) tersimpan di ESP32 dan otomatis dikurangkan saat pengukuran. Pada uji coba awal, K3 sempat menghasilkan bias 200--238~ms dengan HR sekitar 150~bpm, yang berarti \textit{noise} ikut terbaca sebagai denyut. Masalah ini hilang setelah penjepit sensor dililit kertas hitam dan kabel GND yang longgar dipasang ulang, dan data uji awal tidak dipakai.

K5 menghasilkan $\Delta L = 60$~cm dengan ketidakpastian sekitar $\pm$0,5~cm ($\pm$0,8\,\%); yang dicatat hanya nilai $\Delta L$. Simulasi K4 (Lampiran~\ref{lamp:pendukung}) menunjukkan galat $\Delta t$ di bawah 1\,\% pada rentang 50--200~ms dengan SD $\leq$ <<k4sd>>~ms dan $R^2$ = <<k4r2>>, sehingga perpotongan tangen lebih teliti dari periode cuplik 2~ms. Hasil ini hanya memverifikasi algoritma, belum rangkaian fisiknya.

\section{Hasil Pengukuran PWV (K6)}\label{sec:k6}

""" + table('Ringkasan K6 (rata-rata $\\pm$ SD, $n$ = 10 per kondisi, $\\Delta L$ = 60 cm)', 'tab:k6ringkas', '|p{2.0cm}|X|X|p{1.6cm}|p{2.9cm}|', sumrows, size='\\footnotesize') \
    + r"""Ringkasan K6 ditunjukkan pada Tabel~\ref{tab:k6ringkas}. Sebaran tiap rekaman ada pada Gambar~\ref{fig:k6} (Lampiran~\ref{lamp:pendukung}) dan datanya pada Lampiran~\ref{lamp:data}. Saat istirahat, PWV jari tangan--kaki sebesar <<rpwv>> $\pm$ <<rpwvsd>>~m/s dengan CV <<rcv>>\,\%, jadi pengukuran berulangnya konsisten. Nilai ini masih dalam orde PWV arteri perifer dewasa muda, tetapi tidak bisa langsung dibandingkan dengan acuan karotis--femoralis \cite{vanbortel2012} karena lintasannya berbeda. Setelah \textit{squat}, $\Delta t$ turun <<ddt>>\,\% dan PWV naik <<dpwv>>\,\% menjadi <<spwv>> $\pm$ <<spwvsd>>~m/s ($p$ <<ppwv>>), bersamaan dengan HR yang naik <<dhr>>\,\%. Hal ini sesuai teori: tekanan darah yang naik setelah aktivitas membuat dinding arteri bekerja di bagian kurva tekanan--diameter yang lebih kaku, sehingga gelombang merambat lebih cepat \cite{rvasc2010,mukkamala2015}.

\section{Hubungan PWV dan Denyut Jantung}\label{sec:pwvhr}

""" + fig('../figures/gbr3_3_pwv_hr.png', 0.38, 'PWV terhadap HR untuk seluruh 20 rekaman K6', 'fig:pwvhr') + r"""Regresi seluruh rekaman (Gambar~\ref{fig:pwvhr}) menghasilkan $\mathrm{PWV} = <<rslope>>\,\mathrm{HR} + <<rint>>$ dengan $r$ = <<rr>> ($p$ <<rp>>), atau PWV naik sekitar <<r10>>~m/s setiap HR naik 10~bpm. Pada rekaman setelah \textit{squat}, PWV dan HR turun bersamaan selama pemulihan ($r$ = <<rrs>>; Lampiran~\ref{lamp:pendukung}). HR memang dikenal sebagai \textit{confounder} PWV \cite{lantelme2002}, dan karena tekanan darah tidak diukur, pengaruh HR dan tekanan darah tidak bisa dipisahkan. Untuk menilai kekakuan arteri, PWV sebaiknya diukur saat istirahat dan dilaporkan bersama HR.

\section{Tampilan Antarmuka dan Uji Ketahanan}\label{sec:tampilan}

Serial Plotter dipakai untuk mengecek sinyal sebelum merekam; sinyal yang baik terlihat teratur sekitar satu gelombang per detik di kedua kanal. Tangkapan layar pada Lampiran~\ref{lamp:pendukung} diambil saat uji coba awal, sedangkan tampilan saat pengukuran ada di video demo. Uji K7 tidak sempat dilakukan, tetapi dari uji coba terlihat sistem sensitif terhadap cahaya luar, posisi LED, dan sambungan longgar.
""")

# ======================================================= BAB IV
b4 = T(r"""\chapter{ANALISIS KERJA DAN LIMITASI SISTEM}\label{bab:analisis}
\section{Analisis Kinerja Sistem}\label{sec:kinerja}

Ketidakpastian satu rekaman diperkirakan dari tiga sumber yang dianggap saling bebas:
\begin{equation}
\frac{u(\mathrm{PWV})}{\mathrm{PWV}} = \sqrt{\left(\frac{u(\Delta L)}{\Delta L}\right)^2 + \left(\frac{u(\Delta t)}{\Delta t}\right)^2 + \left(\frac{u(\mathrm{bias})}{\Delta t}\right)^2}
\label{eq:ketidakpastian}
\end{equation}

""" + table('Anggaran ketidakpastian PWV (kondisi istirahat)', 'tab:ketidakpastian', '|X|p{4.2cm}|p{2.6cm}|', [
    ['Sumber', 'Nilai', 'Relatif (\\%)'],
    ['$\\Delta L$ (pita ukur, titik anatomi)', '$\\pm$0,5 cm dari 60 cm', n(u_rel_L, 2)],
    [f"$\\Delta t$ median (SD per denyut $\\approx$ {n(sd_beat,2)} ms, 15 nilai)", f"$1{{,}}253 \\times \\mathrm{{SD}}/\\sqrt{{15}} \\approx$ {n(u_dt,2)} ms", n(u_rel_dt, 2)],
    ['Bias K3 (SD antarpercobaan)', f"{n(K3['bias']['sd'],2)} ms", n(u_rel_b, 2)],
    ['\\textbf{Gabungan}', f"$\\pm${n(u_pwv,2)} m/s", f"\\textbf{{{n(u_rel,2)}}}"]], size='\\footnotesize') + r"""Hasilnya (Tabel~\ref{tab:ketidakpastian}) sekitar <<urel>>\,\% ($\pm$<<upwv>>~m/s), lebih kecil dari CV pengukuran berulang (<<rcv>>\,\%). Jadi variasi antarrekaman lebih banyak berasal dari faktor fisiologis (HR, tekanan darah, napas) daripada dari alat. PWV yang tercatat konsisten sekitar 0,3\,\% di atas $10\,\Delta L/\Delta t$ median ($\Delta L$ efektif <<dleff>>~cm), kemungkinan karena dicatat dari baris Serial Monitor yang berbeda; selisih ini jauh di bawah ketidakpastian $\Delta L$.

\section{Limitasi Sistem}\label{sec:limitasi}

\begin{enumerate}[nosep]
\item Hanya satu subjek dan tanpa alat pembanding PWV maupun tensimeter, sehingga akurasi absolut belum tervalidasi.
\item PWV jari tangan--kaki tidak setara dengan PWV karotis--femoralis \cite{laurent2006}, dan $\Delta L$ permukaan tubuh hanya pendekatan panjang arteri \cite{yamashina2002}.
\item K1, K2, dan K7 tidak dilakukan, K4 hanya simulasi, dan catu TL082 sekitar 7~V (dari USB) berada di bawah kondisi uji \textit{datasheet}.
\item Sinyal PPG jari kaki lemah dan peka terhadap suhu, cahaya luar, serta pergeseran sensor.
\end{enumerate}

\section{Saran Pengembangan}\label{sec:saran}

\begin{enumerate}[nosep]
\item Menambah subjek serta memakai tensimeter dan alat PWV komersial sebagai pembanding.
\item Melakukan uji K7 secara kuantitatif dan menambahkan EKG sebagai acuan waktu jantung.
\item Memakai op-amp \textit{rail-to-rail} 5~V dan komponen bertoleransi ketat agar tunda kedua kanal identik.
\end{enumerate}

\section{Kesimpulan}\label{sec:kesimpulan}

\begin{enumerate}[nosep]
\item Sistem PWV 2 titik berbasis dua sensor PPG, TL082, dan ESP32 berhasil dibuat dan bekerja dengan catu USB laptop.
\item Bias antarkanal K3 sebesar <<k3m>> $\pm$ <<k3s>>~ms ($<$1\,\% dari $\Delta t$) dan dikoreksi otomatis.
\item PWV istirahat subjek <<rpwv>> $\pm$ <<rpwvsd>>~m/s dengan CV <<rcv>>\,\%, dan naik <<dpwv>>\,\% menjadi <<spwv>>~m/s setelah \textit{squat} ($p$ <<ppwv>>) seiring kenaikan HR ($r$ = <<rr>>).
\item Ketidakpastian alat sekitar <<urel>>\,\%, lebih kecil dari variasi fisiologis antarrekaman.
\end{enumerate}
""")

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
\chapter{Gambar dan Tabel Pendukung}\label{lamp:pendukung}

Lampiran ini berisi rangkaian catu (Gambar~\ref{fig:catu}), respons frekuensi (Gambar~\ref{fig:bode}), hasil K3 per percobaan (Tabel~\ref{tab:k3}), sebaran data K6 (Gambar~\ref{fig:k6}), hasil simulasi K4 (Tabel~\ref{tab:k4} dan Gambar~\ref{fig:k4}), urutan rekaman K6 (Gambar~\ref{fig:urutan}), serta tangkapan layar Serial Monitor dan Serial Plotter (Gambar~\ref{fig:monitor} dan Gambar~\ref{fig:plotter}). Kedua tangkapan layar diambil saat uji coba awal, sebelum penjepit sensor dililit kertas hitam dan kabel GND diperbaiki, jadi hanya menunjukkan bentuk tampilan dan bukan data hasil: bias K3 yang tampil masih sekitar 200~ms, sinyal pertama di plotter belum teratur, dan sinyal kedua masih datar.

""" + fig('../../hardware/schematic/catu_v2c.png', 0.75, 'Rangkaian catu negatif (\\textit{charge pump}) dan tegangan acuan VREF, dipakai bersama kedua kanal', 'fig:catu', 'Rangkaian catu negatif dan tegangan acuan VREF') \
    + fig('../figures/gbr1_3_bode.png', 0.55, 'Respons frekuensi hasil simulasi fungsi alih, nominal dan 60 variasi toleransi komponen', 'fig:bode', 'Respons frekuensi hasil simulasi fungsi alih') \
    + table('Hasil uji bias antarkanal K3', 'tab:k3', '|X|X|X|X|', k3rows, size='\\footnotesize') \
    + fig('../figures/gbr3_2_istirahat_squat.png', 0.85, '$\\Delta t$, PWV, dan HR pada kondisi istirahat dan setelah \\textit{squat} (titik = rekaman, kotak = rata-rata $\\pm$ SD)', 'fig:k6', '$\\Delta t$, PWV, dan HR pada kondisi istirahat dan setelah \\textit{squat}') \
    + table('Hasil uji $\\Delta t$ terprogram dengan sinyal sintetis (simulasi K4, 5 ulangan)', 'tab:k4', '|X|X|X|X|', k4rows, size='\\footnotesize') \
    + fig('../figures/gbr3_2_linearitas_k4.png', 0.5, 'Linearitas pengukuran $\\Delta t$ (simulasi K4)', 'fig:k4') \
    + fig('../figures/gbr3_4_urutan.png', 0.85, 'PWV dan HR menurut urutan rekaman K6', 'fig:urutan') \
    + fig('../figures/gbr3_5_serial_monitor_ujicoba.jpg', 0.85, 'Tampilan Serial Monitor pada uji coba awal (sebelum perbaikan sensor)', 'fig:monitor') \
    + fig('../figures/gbr3_6_serial_plotter_ujicoba.jpg', 0.65, 'Tampilan Serial Plotter pada uji coba awal (sebelum perbaikan sensor)', 'fig:plotter') + r"""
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
