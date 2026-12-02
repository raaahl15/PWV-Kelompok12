# 🩺 MASTER PROJECT — UAS Instrumentasi Medis 2026
## Topik 12: Pengukur Kecepatan Gelombang Pulsa (PWV) 2-Titik untuk Kekakuan Pembuluh Darah

> **File ini adalah "single source of truth" proyek.** Semua anggota WAJIB membaca file ini sebelum mulai bekerja,
> dan WAJIB mencatat setiap sesi kerja di bagian [§10 Riwayat Pengerjaan](#10-riwayat-pengerjaan-history-log).

| Item | Isi |
|---|---|
| Mata kuliah | Instrumentasi Medis (IM) |
| Kelompok | **2** |
| Topik | **No. 12** |
| Judul | Pengukur Kecepatan Gelombang Pulsa (PWV) 2-Titik untuk Kekakuan Pembuluh Darah |
| Subjek email pengumpulan | `IM_UAS_2_Pengukur Kecepatan Gelombang Pulsa (PWV) 2-Titik untuk Kekakuan Pembuluh Darah` |
| Tujuan email | (lihat PDF panduan UAS) |
| Waktu pengumpulan | **Rabu, 16 Desember 2026 — saat UAS IM berlangsung** (tidak sebelum, tidak sesudah) |
| Rencana proyek | [`docs/PROJECT_PLAN.md`](docs/PROJECT_PLAN.md) — timeline, Gantt, seluruh WO |
| Tempat pengerjaan | **Lab. SSTK saja** (tidak boleh dikerjakan di luar lab) |
| Luaran | (1) Laporan akhir `.pdf` dengan bookmark bab/sub-bab, (2) Video demo (link di dalam laporan) |
| Repo GitHub | https://github.com/raaahl15/PWV-Kelompok12 *(nama repo memakai no. topik, bukan no. kelompok)* |
| Folder Google Drive | https://drive.google.com/drive/folders/1h9gUXwccDeIu5LLPdrteu1EMHQYjmgvE |
| Versi dokumen | v0.1 — 2026-12-02 |

---

## Daftar Isi
1. [Anggota & Pembagian Tugas](#1-anggota--pembagian-tugas)
2. [Ringkasan Tugas & Rubrik](#2-ringkasan-tugas--rubrik)
3. [Konsep Sistem PWV](#3-konsep-sistem-pwv)
4. [Konsep Sistem Kolaborasi (Google Drive + GitHub)](#4-konsep-sistem-kolaborasi-google-drive--github)
5. [Struktur Folder](#5-struktur-folder)
6. [Sistem Work Order (WO)](#6-sistem-work-order-wo)
7. [Aturan Git (Branch, Commit, Review)](#7-aturan-git-branch-commit-review)
8. [Rencana Kerja & Milestone](#8-rencana-kerja--milestone)
9. [Kerangka Laporan Akhir](#9-kerangka-laporan-akhir)
10. [Riwayat Pengerjaan (History Log)](#10-riwayat-pengerjaan-history-log)
11. [Keputusan Teknis (Decision Log)](#11-keputusan-teknis-decision-log)
12. [Masalah & Risiko](#12-masalah--risiko)
13. [Checklist Pengumpulan](#13-checklist-pengumpulan)

---

## 1. Anggota & Pembagian Tugas

| Kode | Nama | NIM | Peran Utama | Tanggung Jawab Rubrik |
|---|---|---|---|---|
| **A** | Amanda Syahla Audreya | 23/513483/TK/56423 | **Hardware & Rekayasa Optik** — rangkaian PPG 2 kanal, filter aktif, penempatan sensor, pencahayaan/shielding | Rekayasa Optik (20%) |
| **B** | Rahul Ghulam Hidayatulloh | 23/519760/TK/57266 | **Firmware & Ekstraksi Fitur** — sampling ADC simultan, deteksi titik fidusial, kalkulasi TDOA (Δt) | Ekstraksi Fitur (25%) |
| **C** | Hanna Priscylla Adoe | 23/520117/TK/57319 | **GUI, Kalibrasi & Dokumentasi** — antarmuka Python, uji kalibrasi & statistik, editor laporan & video | Kalibrasi (25%), UI (15%), Laporan (15%) |

> ⚠️ Pembagian peran A/B/C di atas masih **usulan** (urut sesuai daftar) — silakan ditukar sesuai kesepakatan.
> **Ketua kelompok / integrator** (yang merge ke `main`, pemilik repo & folder Drive): **Rahul Ghulam Hidayatulloh**
> Semua anggota tetap ikut uji coba & review — peran di atas adalah *penanggung jawab*, bukan satu-satunya yang mengerjakan.

---

## 2. Ringkasan Tugas & Rubrik

**Spesifikasi topik 12 (dari panduan):**

| Blok | Isi |
|---|---|
| Sensor | 2 unit modul optik PPG (jari tangan & jari kaki) |
| Pengondisi sinyal & pemroses | Dual-channel active filter & op-amp · Sampling ADC simultan 2 kanal · Kalkulasi TDOA (*Time Difference of Arrival*) |
| Tampilan / GUI | Plot 2 gelombang pulsa bersamaan · Penanda selisih waktu puncak (Δt) · Estimasi PWV (m/s) |
| Interaksi masukan | **Keyboard:** input parameter jarak fisik antar 2 sensor (cm) via GUI |

**Rubrik & cara kita memenuhinya:**

| Kriteria | Bobot | Indikator (panduan) | Interpretasi untuk Topik 12 | PIC |
|---|---|---|---|---|
| Rekayasa Optik | 20% | Kualitas penyetelan fisik sensor (posisi & pencahayaan); alasan teknis tahapan pengkondisian sinyal | Klip/penjepit sensor yang konsisten, tekanan kontak stabil, pelindung cahaya ambien (shroud hitam), arus LED, justifikasi cut-off filter & gain | A |
| Ekstraksi Fitur | 25% | Ekstraksi fitur deterministik; robust terhadap fluktuasi posisi/pencahayaan | Deteksi *foot* gelombang (intersecting tangent / maks. turunan ke-2) secara deterministik; uji ulang dengan geser posisi & ubah cahaya | B |
| Kalibrasi | 25% | Validitas konversi ke besaran fisis nyata; penyajian galat, SD, dsb. | ADC→Volt, indeks sampel→ms, pengukuran jarak (cm→m), uji delay antar-kanal (harus ≈ 0 ms), uji Δt dengan sinyal referensi; tabel mean, SD, CV, galat | C (+B) |
| Antarmuka (UI) | 15% | Label besaran fisis, bounding box/penanda metrik, grafik tren | Label satuan (V, ms, m/s, BPM), marker puncak/foot, garis Δt, grafik tren PWV, input jarak | C |
| Laporan & Demo | 15% | Rapi & ringkas, maks. 8 halaman inti (Bab 1–4), blok diagram jelas | Template laporan + bookmark PDF, video demo dari setup → tampilan | C (+semua) |

> ⚠️ **Catatan:** Rubrik panduan memakai istilah umum (mis. "posisi kamera", "konversi piksel"). Untuk topik 12 kita
> interpretasikan sebagai *penempatan sensor optik PPG* dan *konversi data mentah (count ADC / indeks sampel) ke besaran fisis*.
> **Konfirmasi interpretasi ini ke dosen/asisten** → catat jawabannya di [§11 Decision Log](#11-keputusan-teknis-decision-log).

---

## 3. Konsep Sistem PWV

### 3.1 Prinsip
Gelombang pulsa dari jantung tiba di jari tangan lebih dulu daripada di jari kaki. Selisih waktu kedatangan (Δt)
dan selisih panjang lintasan arteri (ΔL) memberikan kecepatan gelombang pulsa:

```
            ΔL           L_kaki − L_tangan
   PWV  =  ────    =    ───────────────────     [m/s]
            Δt          t_foot,kaki − t_foot,tangan
```

- **ΔL** diinput lewat keyboard di GUI (cm → dikonversi ke m). Diukur dengan meteran: jarak *takik suprasternal → jari kaki*
  dikurangi jarak *takik suprasternal → jari tangan* (metode pengukuran dicatat di Decision Log).
- **Δt** dihitung otomatis dari titik fidusial (disarankan **foot / onset** gelombang, bukan puncak sistolik, karena
  foot lebih sedikit terpengaruh pantulan gelombang). Rata-rata dari beberapa siklus jantung.
- PWV makin tinggi → pembuluh darah makin kaku. Nilai tipikal perifer orang dewasa sehat kira-kira 5–12 m/s
  (verifikasi dengan referensi, simpan di `docs/references/`).

### 3.2 Blok Diagram

```
 ┌──────────────┐   ┌───────────────────────┐
 │ PPG CH1      │──▶│ TIA / Buffer → HPF    │──┐
 │ Jari tangan  │   │ 0.5 Hz → Gain → LPF   │  │    ┌────────────────────┐    ┌──────────────────────────┐
 └──────────────┘   └───────────────────────┘  ├──▶ │ Mikrokontroler      │──▶ │ Laptop (Python)          │
 ┌──────────────┐   ┌───────────────────────┐  │    │ ADC simultan 2 CH   │USB │ • Filter digital         │
 │ PPG CH2      │──▶│ (rangkaian identik)   │──┘    │ fs ≥ 500 Hz, timer  │    │ • Deteksi foot / puncak  │
 │ Jari kaki    │   │                       │       │ interrupt, timestamp│    │ • TDOA → Δt              │
 └──────────────┘   └───────────────────────┘       └────────────────────┘    │ • PWV = ΔL / Δt          │
                                                                               │ • GUI: plot, marker, tren│
                                                       Keyboard: input ΔL ───▶ └──────────────────────────┘
```

> Versi rapi blok diagram (draw.io / PNG) disimpan di `report/figures/blok_diagram.*`.

### 3.3 Spesifikasi Awal (draf — finalkan lewat WO)

| Parameter | Target awal | Alasan |
|---|---|---|
| Sensor | 2× modul PPG reflektif (mis. Pulse Sensor analog / LED IR + photodiode) — **identik** | Respon fasa dua kanal harus sama agar Δt tidak bias |
| Filter analog | Bandpass ±0.5–10 Hz (HPF orde-1 + LPF aktif orde-2), **komponen identik di 2 kanal** | Buang DC & drift napas; 10 Hz menjaga ketajaman foot (5 Hz bisa terlalu menumpulkan onset) |
| Penguatan | Disetel agar sinyal ±60–80% rentang ADC | Resolusi maksimum tanpa clipping |
| ADC | 2 kanal, ≥ 10 bit | — |
| Sampling | **≥ 500 Hz per kanal** (resolusi waktu ≤ 2 ms); idealnya 1 kHz | Δt tangan–kaki hanya ~100–250 ms, jadi resolusi 2 ms ≈ 1–2% galat |
| Skew antar-kanal | Dikompensasi (ADC multiplex membaca berurutan, ada jeda µs) | Diukur di uji kalibrasi |
| Komunikasi | Serial USB ≥ 115200 baud, format `t_us,ch1,ch2\n` | Ada timestamp per sampel |
| GUI | Python (PyQtGraph / Matplotlib) | Real-time & mudah dibuat |

### 3.4 Algoritma Ekstraksi Fitur (deterministik)
1. Filter digital zero-phase (Butterworth bandpass, `filtfilt`) — **parameter sama untuk kedua kanal**.
2. Normalisasi amplitudo per kanal (agar robust terhadap perubahan intensitas cahaya).
3. Deteksi puncak sistolik (min. jarak antar puncak ~0.33 s ↔ HR ≤ 180 BPM) untuk segmentasi siklus.
4. Tentukan **foot** tiap siklus: metode *intersecting tangent* (perpotongan garis minimum lokal dengan garis tangen
   di titik kemiringan maksimum), alternatif: maksimum turunan ke-2.
5. Pasangkan foot CH1 & CH2 dari siklus yang sama → Δt_i. Tolak outlier (mis. di luar median ± 3·MAD).
6. Δt = median Δt_i ; PWV = ΔL / Δt. Tampilkan juga SD dan jumlah siklus valid.
7. (Pembanding) Cross-correlation dua sinyal sebagai validasi Δt.

### 3.5 Rencana Kalibrasi & Pengujian
| ID | Uji | Cara | Output |
|---|---|---|---|
| K1 | ADC → Volt | Input tegangan DC diketahui (multimeter) ke tiap kanal | Kurva & persamaan konversi, galat |
| K2 | Waktu sampel | Bandingkan jumlah sampel vs waktu nyata (timestamp µs) / sinyal generator frekuensi diketahui | fs aktual, jitter |
| K3 | **Delay antar-kanal (zero-delay test)** | Sinyal **sama** dimasukkan ke CH1 & CH2 (atau kedua sensor di jari yang sama) | Δt bias sistem (harus ≈ 0) → dipakai sebagai koreksi |
| K4 | Δt diketahui | Function generator / Arduino kedua yang mengeluarkan 2 pulsa dengan delay terprogram (mis. 50, 100, 150, 200 ms) | Galat Δt, linearitas |
| K5 | Jarak | Ukur ΔL 3× oleh 2 orang berbeda | Mean ± SD ΔL |
| K6 | Repeatability subjek | 3 subjek × 5 pengukuran × 30 s | Mean, SD, CV PWV; HR dibandingkan oksimeter |
| K7 | Robustness | Ulangi K6 dengan variasi posisi sensor & lampu ruangan on/off | Perubahan Δt/PWV (%) |

---

## 4. Konsep Sistem Kolaborasi (Google Drive + GitHub)

### 4.1 Pembagian peran platform

| Jenis berkas | Disimpan di | Alasan |
|---|---|---|
| Kode firmware & Python GUI | **GitHub** | Versioning per baris, review, rollback |
| Dokumen teks (`MASTER_PROJECT.md`, Work Order, catatan) | **GitHub** | History otomatis, mudah di-diff |
| Data uji kecil (`.csv` < 5 MB) | **GitHub** `data/` | Bisa dilacak bersama kodenya |
| Skematik, BOM | **GitHub** `hardware/` (file sumber + PNG ekspor) | — |
| Draft laporan (Google Docs), foto setup, video demo, data mentah besar | **Google Drive** | File besar / kolaborasi menulis real-time |
| Laporan final `.pdf` | Drive **dan** GitHub `report/` | Arsip final |

**Aturan emas:** *Kode & teks → GitHub. File besar & media → Drive.* Setiap file di Drive yang penting
dicantumkan link-nya di Work Order terkait atau di file `media/LINKS.md`.

### 4.2 Struktur Google Drive (mirror)
```
📁 IM_UAS_2_PWV/                      (shared ke 3 anggota, akses Editor)
├── 📁 01_Laporan/                     Google Docs draft laporan + PDF final
├── 📁 02_Foto_Setup/                  foto penempatan sensor, rangkaian, lab
├── 📁 03_Video/                       rekaman mentah + video demo final
├── 📁 04_Data_Mentah_Besar/           rekaman panjang (> 5 MB)
├── 📁 05_Referensi/                   jurnal / datasheet PDF
└── 📁 99_Arsip/                       versi lama (jangan dihapus, pindah ke sini)
```
Penamaan file Drive: `YYYYMMDD_WO-XXX_deskripsi_singkat.ext` → contoh `20261205_WO-004_foto_posisi_sensor_kaki.jpg`.

### 4.3 Alur kerja harian (di Lab SSTK)
```
 1. git pull origin main                     ← sinkron dulu
 2. Pilih / ambil Work Order di work-orders/01-open → pindah ke 02-in-progress, isi "Assignee"
 3. git checkout -b wo-XXX-nama-singkat      ← branch per WO
 4. Kerjakan → commit kecil & sering:  "[WO-XXX] pesan"
 5. Upload file besar ke Drive → tempel link di WO
 6. Isi log progres di file WO + tambah 1 baris di §10 History Log
 7. git push -u origin wo-XXX-nama-singkat → buat Pull Request
 8. Pindah WO ke 03-review → 1 anggota lain review → merge → pindah WO ke 04-done
```

### 4.4 Setup awal (sekali saja)
1. Ketua membuat repo **private** di GitHub → upload isi folder ini → invite 2 anggota sebagai *collaborator*.
2. Settings → Branches → proteksi `main` (wajib Pull Request, minimal 1 approval).
3. Ketua membuat folder Drive sesuai §4.2 → share ke anggota (Editor).
4. Isi link repo & Drive di tabel atas file ini; isi nama/NIM di §1.
5. Setiap anggota: `git clone`, set `git config user.name` & `user.email`.

---

## 5. Struktur Folder
```
PWV-Kelompok12/
├── MASTER_PROJECT.md        ← file ini (konsep, aturan, history)
├── docs/PROJECT_PLAN.md     ← rencana, timeline & Gantt chart
├── README.md                ← ringkasan singkat + cara menjalankan
├── .gitignore
├── work-orders/             ← hasil pengerjaan kelompok (lihat §6)
│   ├── README.md            ← panduan & indeks WO
│   ├── _TEMPLATE_WO.md
│   ├── 01-open/             ← belum dikerjakan
│   ├── 02-in-progress/      ← sedang dikerjakan
│   ├── 03-review/           ← menunggu review/revisi
│   └── 04-done/             ← selesai & disetujui
├── hardware/
│   ├── schematic/           ← skematik (KiCad/Fritzing/draw.io) + PNG
│   └── bom/                 ← daftar komponen
├── firmware/                ← kode mikrokontroler (Arduino/ESP32)
├── software/
│   ├── gui/                 ← aplikasi Python GUI
│   └── processing/          ← algoritma filter, deteksi foot, TDOA
├── calibration/             ← skrip & hasil uji K1–K7
├── data/
│   ├── raw/                 ← rekaman mentah .csv (kecil)
│   └── processed/           ← hasil olah
├── report/
│   └── figures/             ← gambar untuk laporan
├── media/                   ← LINKS.md ke foto/video di Drive
└── docs/references/         ← ringkasan referensi, datasheet
```

---

## 6. Sistem Work Order (WO)

**Work Order = satu unit pekerjaan** yang punya tujuan, penanggung jawab, hasil (deliverable), dan riwayat revisi.
Folder `work-orders/` adalah *papan kanban berbasis folder*: status WO = folder tempat file berada.

| Status | Folder | Artinya |
|---|---|---|
| OPEN | `01-open/` | Siap diambil |
| IN PROGRESS | `02-in-progress/` | Sedang dikerjakan (wajib ada Assignee) |
| REVIEW | `03-review/` | Hasil diajukan, menunggu cek anggota lain. Bisa dikembalikan ke `02` jika perlu revisi |
| DONE | `04-done/` | Diterima. Jika perlu direvisi lagi → buat revisi baru (Rev B, C…) dan pindah ke `02` |

- **Penamaan:** `WO-XXX_judul-singkat.md` (nomor 3 digit, tidak pernah dipakai ulang).
- **Pindah status:** `git mv work-orders/01-open/WO-003_x.md work-orders/02-in-progress/` (agar history file tetap terlacak).
- **Revisi:** jangan hapus isi lama — tambahkan baris di tabel *Riwayat Revisi* dalam WO (Rev A → B → C).
- **Hasil kerja** (kode, gambar, data) disimpan di folder teknisnya; WO hanya **menautkan** ke sana.
- Indeks semua WO ada di `work-orders/README.md` — update setiap ada WO baru/pindah status.

---

## 7. Aturan Git (Branch, Commit, Review)

| Hal | Aturan |
|---|---|
| Branch utama | `main` — selalu dalam keadaan bisa jalan. Tidak boleh push langsung |
| Branch kerja | `wo-XXX-deskripsi` (contoh `wo-005-deteksi-foot`) |
| Pesan commit | `[WO-XXX] kata kerja + apa` → `[WO-005] tambah deteksi foot intersecting tangent` |
| Pull Request | Judul `WO-XXX: ...`, isi: apa yang berubah, cara mengetes, screenshot bila GUI |
| Review | Minimal 1 anggota lain approve. Komentar revisi ditulis di PR, ringkasannya di WO |
| Konflik | Yang membuat PR yang menyelesaikan konflik. Kalau ragu → tanya di grup sebelum force apa pun |
| Jangan commit | File > 5 MB, video, `.venv/`, `__pycache__/`, file credential |
| Tag rilis | `v0.x` per milestone, `v1.0-final` saat pengumpulan |

---

## 8. Rencana Kerja & Milestone

> **UAS IM: Rabu, 16 Desember 2026** (pengumpulan saat UAS). Rencana lengkap — jadwal harian, **Gantt chart**,
> RACI, jalur kritis & rencana cadangan — ada di **[`docs/PROJECT_PLAN.md`](docs/PROJECT_PLAN.md)**.

| Milestone / Gate | Isi | WO terkait | Target | Status |
|---|---|---|---|---|
| M0 Kick-off | Repo, Drive, pembagian tugas | WO-001 | Rab 02/12 | 🟨 |
| G1 Design Freeze | Spesifikasi final, skematik + simulasi, BOM, komponen tersedia | WO-002, WO-003, WO-011 | Jum 04/12 | ⬜ |
| G2 Hardware & Akuisisi | 2 kanal PPG jalan, firmware stream ≥ 500 Hz, data sintetis siap | WO-004, WO-005, WO-012 | Rab 09/12 | ⬜ |
| G3 End-to-End | Sensor → GUI real-time (Δt & PWV), algoritma selesai | WO-006, WO-007, WO-013 | Jum 11/12 | ⬜ |
| G4 Data Lengkap | Uji K1–K7 + statistik, video direkam | WO-008, WO-010 | Sen 14/12 | ⬜ |
| G5 Freeze Final | PDF final + bookmark, video online, tag `v1.0-final` | WO-009, WO-010, WO-014 | Sel 15/12 15.00 | ⬜ |
| M8 Submit | Kirim email **saat UAS** | WO-014 | **Rab 16/12** | ⬜ |

Legenda: ⬜ belum · 🟨 jalan · 🟦 review · ✅ selesai

---

## 9. Kerangka Laporan Akhir
(Sesuai format panduan. **Maks. 8 halaman inti untuk Bab 1–4.** Gunakan Heading 1/2 agar bookmark PDF otomatis.)

1. **Judul**
2. **Daftar anggota & pembagian tugas** (ambil dari §1)
3. **Bab 1 – Deskripsi Sistem & Dasar Perancangan**: 1.1 Latar belakang PWV · 1.2 Blok diagram · 1.3 Spesifikasi sensor · 1.4 DED (*Detailed Engineering Design*) rangkaian
4. **Bab 2 – Metodologi**: 2.1 Setup & penempatan sensor · 2.2 Akuisisi data · 2.3 Algoritma ekstraksi fitur & TDOA · 2.4 Desain GUI · 2.5 Prosedur kalibrasi
5. **Bab 3 – Hasil & Pembahasan**: 3.1 Hasil kalibrasi (K1–K5) · 3.2 Hasil pengukuran subjek (K6) · 3.3 Uji robustness (K7) · 3.4 Tampilan GUI
6. **Bab 4 – Analisis Kerja & Limitasi Sistem**
7. Link video demo · Daftar pustaka

---

## 10. Riwayat Pengerjaan (History Log)

> **Wajib diisi setiap sesi kerja** (1 baris per orang per sesi). Terbaru di **paling bawah**.
> Format waktu: `YYYY-MM-DD`. Detail teknis ditulis di file WO, di sini cukup ringkas.

| Tanggal | Anggota | WO | Yang dikerjakan | Hasil / Link | Selanjutnya |
|---|---|---|---|---|---|
| 2026-12-02 | Rahul + Rakai | WO-001 | Membuat konsep sistem, struktur repo, MASTER_PROJECT.md, template & backlog WO-001 s/d WO-010 | Commit awal repo | Buat repo GitHub & folder Drive, isi nama anggota |
| 2026-12-02 | Rahul + Rakai | WO-001 | Membuat folder Google Drive `IM_UAS_2_PWV` + 6 subfolder (§4.2), upload MASTER_PROJECT.md & zip | Link Drive di header | Buat repo GitHub (manual), share Drive ke anggota |
| 2026-12-02 | Rahul + Rakai | WO-001 | Repo GitHub `raaahl15/PWV-Kelompok12` dibuat & struktur proyek di-push | Link repo di header | Invite collaborator, proteksi `main`, share Drive |
| 2026-12-02 | Rahul + Rakai | WO-001 | Koreksi: kelompok **2** (topik 12). Isi nama & NIM anggota, ubah subjek email & folder Drive jadi `IM_UAS_2_PWV` | Commit ini | Sepakati peran A/B/C |
| 2026-12-02 | Rahul + Rakai | WO-001 | Penetapan ketua kelompok: Rahul | — | Sepakati peran A/B/C, invite collaborator |
| 2026-12-02 | Rahul + Rakai | WO-001 | Menyusun PROJECT_PLAN v1.0 (timeline 2–16 Des, Gantt, RACI, jalur kritis, contingency); menambah WO-011 s/d WO-014; jadwal & PIC semua WO diisi; WO-001 → in-progress | `docs/PROJECT_PLAN.md` | G1 Design Freeze Jum 04/12 |
| | | | | | |

---

## 11. Keputusan Teknis (Decision Log)

> Setiap keputusan penting (pilih sensor, cut-off filter, metode foot, dll.) dicatat agar bisa dijelaskan di laporan.

| ID | Tanggal | Keputusan | Alasan | Alternatif yang ditolak | Diputuskan oleh |
|---|---|---|---|---|---|
| D-01 | 2026-12-02 | Gunakan **foot** gelombang (bukan puncak) sebagai titik fidusial Δt | Foot lebih sedikit dipengaruhi pantulan gelombang & bentuk gelombang yang berbeda di tangan vs kaki | Puncak sistolik (lebih mudah, tapi bias) | Draf — konfirmasi kelompok |
| D-02 | 2026-12-02 | Sampling ≥ 500 Hz per kanal | Δt tangan–kaki ~100–250 ms; resolusi 2 ms menjaga galat ≲ 2% | 100–200 Hz (galat 5–10%) | Draf |
| D-03 | | Interpretasi rubrik "kamera/piksel" untuk topik PPG | _(tunggu konfirmasi dosen/asisten)_ | | |

---

## 12. Masalah & Risiko

| ID | Risiko / Masalah | Dampak | Mitigasi | Status |
|---|---|---|---|---|
| R-01 | Sinyal PPG jari kaki lemah (perfusi rendah, kaki dingin) | Foot sulit dideteksi | Gain CH2 lebih tinggi (catat!), hangatkan kaki, shroud cahaya, tekanan klip konsisten | Terbuka |
| R-02 | Respon fasa filter 2 kanal berbeda | Bias Δt | Komponen identik (toleransi 1%), uji K3, koreksi offset | Terbuka |
| R-03 | Artefak gerak | Δt outlier | Subjek diam/duduk, tolak outlier (MAD), rata-rata banyak siklus | Terbuka |
| R-04 | Pengerjaan hanya boleh di Lab SSTK | Waktu terbatas | Jadwal lab tetap per minggu, siapkan kode GUI dengan data rekaman sebelumnya | Terbuka |
| R-05 | Konflik Git / file tertimpa | Kerja hilang | Branch per WO, PR, jangan edit file yang sama bersamaan | Terbuka |

---

## 13. Checklist Pengumpulan
- [ ] Laporan PDF: judul, anggota & tugas, Bab 1–4, **bookmark** bab/sub-bab berfungsi
- [ ] Bab 1–4 ≤ 8 halaman, ada blok diagram jelas
- [ ] Tabel kalibrasi berisi galat, SD (dan CV)
- [ ] Link video demo (setup → tampilan) di dalam laporan, akses "Anyone with the link"
- [ ] Subjek email: `IM_UAS_2_Pengukur Kecepatan Gelombang Pulsa (PWV) 2-Titik untuk Kekakuan Pembuluh Darah`
- [ ] Dikirim **saat UAS** berlangsung
- [ ] Repo di-tag `v1.0-final`, PDF final juga ada di Drive `01_Laporan/`
