# 🗓️ PROJECT PLAN — Kelompok 2 · Topik 12 (PWV 2-Titik)

> Rencana kerja lengkap dari kick-off (**Rabu, 2 Des 2026**) sampai pengumpulan saat **UAS IM — Rabu, 16 Des 2026**.
> Dokumen induk: [`MASTER_PROJECT.md`](../MASTER_PROJECT.md) · Papan kerja: [`work-orders/`](../work-orders/README.md)
> Versi: v1.0 — 2026-12-02 · Disusun: Rahul (ketua) + Rakai

---

## Daftar Isi
1. [Ringkasan & Asumsi](#1-ringkasan--asumsi)
2. [Tim & Matriks Tanggung Jawab (RACI)](#2-tim--matriks-tanggung-jawab-raci)
3. [Fase & Milestone (Quality Gate)](#3-fase--milestone-quality-gate)
4. [Gantt Chart](#4-gantt-chart)
5. [Jadwal Harian Lengkap](#5-jadwal-harian-lengkap)
6. [Daftar Seluruh Work Order](#6-daftar-seluruh-work-order)
7. [Dependensi & Jalur Kritis](#7-dependensi--jalur-kritis)
8. [Jadwal Penulisan Laporan](#8-jadwal-penulisan-laporan)
9. [Rutinitas Harian & Komunikasi](#9-rutinitas-harian--komunikasi)
10. [Rencana Cadangan (Contingency)](#10-rencana-cadangan-contingency)
11. [Hari-H UAS (16 Des)](#11-hari-h-uas-16-des)

---

## 1. Ringkasan & Asumsi

| Item | Nilai |
|---|---|
| Mulai | Rabu, 2 Des 2026 |
| Code freeze & laporan final | **Selasa, 15 Des 2026 (sore)** |
| Pengumpulan | **Rabu, 16 Des 2026 — saat UAS berlangsung** (tidak boleh sebelum/sesudah) |
| Total hari kalender | 15 hari |
| Hari kerja lab (Senin–Jumat) | **10 hari**: 2, 3, 4, 7, 8, 9, 10, 11, 14, 15 Des |
| Akhir pekan | 5–6 & 12–13 Des → **buffer** (hanya jika Lab SSTK buka) |

**Asumsi (cek & koreksi bila salah):**
1. Semua pengerjaan **di Lab SSTK** (sesuai panduan). Jam lab diasumsikan ± 08.00–16.00 → isi jam pasti di §9.
2. Lab tutup Sabtu–Minggu. Jika buka, pakai sebagai buffer, **bukan** untuk menjadwalkan pekerjaan baru.
3. Komponen dasar (op-amp, R, C, LED IR, photodiode / modul pulse sensor, mikrokontroler) tersedia di lab atau bisa dibeli paling lambat **Jumat, 4 Des**.
4. Setiap anggota hadir minimal di hari-hari *wajib hadir* (lihat §5).

**Prinsip jadwal:** *software tidak menunggu hardware.* Algoritma & GUI dikembangkan paralel memakai **sinyal sintetis** (WO-012), lalu disatukan di integrasi (WO-013).

---

## 2. Tim & Matriks Tanggung Jawab (RACI)

| Kode | Nama | NIM | Peran |
|---|---|---|---|
| A | Amanda Syahla Audreya | 23/513483/TK/56423 | Hardware & Rekayasa Optik |
| B | **Rahul Ghulam Hidayatulloh** (Ketua) | 23/519760/TK/57266 | Firmware, Ekstraksi Fitur, Integrator Git |
| C | Hanna Priscylla Adoe | 23/520117/TK/57319 | GUI, Kalibrasi, Laporan & Video |

> Peran A/C masih **usulan** — ubah di sini + MASTER_PROJECT §1 jika ditukar.

**R** = mengerjakan · **A** = penanggung jawab akhir/approve · **C** = dimintai masukan · **I** = diberi info

| WO | Pekerjaan | Amanda (A) | Rahul (B) | Hanna (C) | Reviewer |
|---|---|:-:|:-:|:-:|---|
| WO-001 | Setup kolaborasi | I | **R/A** | I | — |
| WO-002 | Studi literatur & spesifikasi | R | **R/A** | R | semua |
| WO-003 | Desain rangkaian, skematik, BOM | **R/A** | C | I | Rahul |
| WO-011 | Pengadaan komponen & alat | **R/A** | C | R | Rahul |
| WO-004 | Perakitan & penyetelan optik | **R/A** | C | I | Hanna |
| WO-005 | Firmware akuisisi | C | **R/A** | I | Amanda |
| WO-012 | Sinyal sintetis & generator uji | I | **R/A** | R | Hanna |
| WO-006 | Algoritma filter/foot/TDOA/PWV | I | **R/A** | C | Hanna |
| WO-007 | GUI real-time | I | C | **R/A** | Rahul |
| WO-013 | Integrasi sistem end-to-end | R | **R/A** | R | semua |
| WO-008 | Kalibrasi & pengujian K1–K7 | R | R | **R/A** | Rahul |
| WO-009 | Laporan akhir | R | R | **R/A** | semua (silang) |
| WO-010 | Video demo | R | R | **R/A** | Rahul |
| WO-014 | Final check & pengumpulan | C | **R/A** | R | semua |

**Beban kerja kasar** (hari-orang): Amanda ≈ 9 · Rahul ≈ 10 · Hanna ≈ 10.

---

## 3. Fase & Milestone (Quality Gate)

| Fase | Periode | Milestone / Gate | Tanggal Gate | Kriteria LOLOS gate |
|---|---|---|---|---|
| 0. Inisiasi | 2 Des | **M0 – Kick-off** | Rab 2 Des | Repo & Drive siap, peran disepakati, semua bisa push |
| 1. Desain | 2–4 Des | **G1 – Design Freeze** | Jum 4 Des | Spesifikasi final, skematik + simulasi Bode, BOM, komponen ada di tangan, blok diagram jadi |
| 2. Build paralel | 7–9 Des | **G2 – Hardware & Akuisisi Siap** | Rab 9 Des | 2 kanal PPG tampil jelas di osiloskop; firmware stream `t_us,ch1,ch2` stabil ≥ 500 Hz |
| 3. Integrasi | 10–11 Des | **G3 – Sistem End-to-End** | Jum 11 Des | Sensor → GUI real-time menampilkan 2 gelombang, marker Δt & PWV (m/s); uji K1–K3 selesai |
| 4. Validasi | 11–14 Des | **G4 – Data Lengkap** | Sen 14 Des | K4–K7 selesai, tabel mean/SD/CV/galat, video direkam |
| 5. Penutupan | 14–15 Des | **G5 – Freeze Final** | Sel 15 Des 15.00 | PDF final + bookmark, link video aktif, tag `v1.0-final`, draft email siap |
| 6. Pengumpulan | 16 Des | **M8 – Submit** | Rab 16 Des (saat UAS) | Email terkirim dengan subjek benar |

> **Aturan gate:** jika gate tidak lolos pada tanggalnya → rapat 15 menit di akhir hari, aktifkan rencana cadangan (§10), catat di MASTER_PROJECT §12.

---

## 4. Gantt Chart

> Diagram di bawah dirender otomatis di GitHub (Mermaid). Akhir pekan diarsir/dilewati.

```mermaid
gantt
    title Kelompok 2 · Topik 12 — PWV 2-Titik (2–16 Des 2026)
    dateFormat  YYYY-MM-DD
    axisFormat  %d %b
    excludes    weekends
    todayMarker on

    section 0 · Inisiasi
    WO-001 Setup repo, Drive, peran      :done,   wo001, 2026-12-02, 1d
    M0 Kick-off                           :milestone, m0, 2026-12-02, 0d

    section 1 · Desain
    WO-002 Studi literatur & spesifikasi  :active, wo002, 2026-12-02, 2d
    WO-003 Desain rangkaian, simulasi, BOM:        wo003, 2026-12-03, 2d
    WO-011 Pengadaan komponen & alat      :        wo011, 2026-12-03, 2d
    G1 Design Freeze                      :milestone, g1, 2026-12-04, 0d

    section 2 · Build paralel
    WO-004 Perakitan & penyetelan optik   :        wo004, 2026-12-07, 3d
    WO-005 Firmware akuisisi 2 kanal      :        wo005, 2026-12-04, 3d
    WO-012 Sinyal sintetis & generator uji:        wo012, 2026-12-04, 2d
    WO-006 Algoritma foot, TDOA, PWV      :        wo006, 2026-12-07, 4d
    WO-007 GUI real-time                  :        wo007, 2026-12-07, 5d
    G2 Hardware & akuisisi siap           :milestone, g2, 2026-12-09, 0d

    section 3 · Integrasi
    WO-013 Integrasi end-to-end           :crit,   wo013, 2026-12-10, 2d
    G3 Sistem end-to-end                  :milestone, g3, 2026-12-11, 0d

    section 4 · Validasi
    WO-008 Kalibrasi & pengujian K1–K7    :crit,   wo008, 2026-12-10, 3d
    WO-010 Video demo (rekam & edit)      :        wo010, 2026-12-14, 2d
    G4 Data lengkap                       :milestone, g4, 2026-12-14, 0d

    section 5 · Laporan & Penutupan
    WO-009 Laporan (Bab 1–2 bertahap)     :        wo009a, 2026-12-08, 4d
    WO-009 Laporan (Bab 3–4 + final PDF)  :crit,   wo009b, 2026-12-14, 2d
    WO-014 Final check & persiapan kirim  :crit,   wo014, 2026-12-15, 1d
    G5 Freeze final                       :milestone, g5, 2026-12-15, 0d

    section 6 · UAS
    Kirim email saat UAS                  :milestone, m8, 2026-12-16, 0d
```

### Gantt versi teks (cadangan bila Mermaid tidak tampil)

Legenda: `█` dikerjakan · `◆` gate/milestone · `░` akhir pekan (buffer) · `★` UAS

| WO / Tanggal (Des) | 02 Rab | 03 Kam | 04 Jum | 05 Sab | 06 Min | 07 Sen | 08 Sel | 09 Rab | 10 Kam | 11 Jum | 12 Sab | 13 Min | 14 Sen | 15 Sel | 16 Rab |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| WO-001 Setup (Rahul) | █◆ | | | ░ | ░ | | | | | | ░ | ░ | | | |
| WO-002 Literatur (Semua) | █ | █ | | ░ | ░ | | | | | | ░ | ░ | | | |
| WO-003 Desain rangkaian (Amanda) | | █ | █◆ | ░ | ░ | | | | | | ░ | ░ | | | |
| WO-011 Pengadaan (Amanda, Hanna) | | █ | █ | ░ | ░ | | | | | | ░ | ░ | | | |
| WO-005 Firmware (Rahul) | | | █ | ░ | ░ | █ | █ | | | | ░ | ░ | | | |
| WO-012 Sinyal sintetis (Rahul, Hanna) | | | █ | ░ | ░ | █ | | | | | ░ | ░ | | | |
| WO-004 Perakitan & optik (Amanda) | | | | ░ | ░ | █ | █ | █◆ | | | ░ | ░ | | | |
| WO-006 Algoritma (Rahul) | | | | ░ | ░ | █ | █ | █ | █ | | ░ | ░ | | | |
| WO-007 GUI (Hanna) | | | | ░ | ░ | █ | █ | █ | █ | █ | ░ | ░ | | | |
| WO-013 Integrasi (Semua) | | | | ░ | ░ | | | | █ | █◆ | ░ | ░ | | | |
| WO-008 Kalibrasi (Hanna +) | | | | ░ | ░ | | | | █ | █ | ░ | ░ | █◆ | | |
| WO-009 Laporan (Hanna +) | | | | ░ | ░ | | █ | █ | █ | █ | ░ | ░ | █ | █ | |
| WO-010 Video (Hanna +) | | | | ░ | ░ | | | | | | ░ | ░ | █ | █ | |
| WO-014 Final & kirim (Rahul) | | | | ░ | ░ | | | | | | ░ | ░ | | █◆ | ★ |

---

## 5. Jadwal Harian Lengkap

> ✅ = wajib hadir semua · Output harian **wajib** di-commit/push sebelum pulang + 1 baris di History Log.

### Minggu 1 — Inisiasi & Desain

| Hari | Amanda (A) | Rahul (B) | Hanna (C) | Output akhir hari |
|---|---|---|---|---|
| **Rab 2 Des** ✅ | Baca panduan & MASTER_PROJECT; cari referensi rangkaian PPG | WO-001: undang collaborator, proteksi `main`, share Drive; kick-off | Cari referensi PWV & metode kalibrasi | Semua bisa clone & push; peran disepakati |
| **Kam 3 Des** ✅ | WO-003: hitung filter & gain, mulai simulasi; WO-011: daftar komponen | WO-002: finalkan spesifikasi §3.3 & Decision Log D-01/D-02; tanya dosen soal rubrik (D-03) | WO-011: cek stok lab / beli komponen; WO-002: draft Bab 1.1 teori | Spesifikasi final, BOM draf, daftar belanja |
| **Jum 4 Des** ✅ | WO-003: skematik final + Bode plot; WO-011: komponen terkumpul | WO-005: kerangka firmware (timer interrupt, serial); WO-012: generator sinyal PPG sintetis | WO-012: bantu data sintetis; buat blok diagram rapi (draw.io) | **◆ G1 Design Freeze** |
| Sab–Min 5–6 Des | *buffer (jika lab buka)* | *buffer* | *buffer* | — |

### Minggu 2 — Build Paralel & Integrasi

| Hari | Amanda (A) | Rahul (B) | Hanna (C) | Output akhir hari |
|---|---|---|---|---|
| **Sen 7 Des** ✅ | WO-004: rakit kanal 1 (tangan) di breadboard, cek osiloskop | WO-005: sampling 2 kanal ≥ 500 Hz, ukur fs & skew; WO-006: mulai filter digital | WO-007: kerangka GUI (2 plot, input jarak) dengan data sintetis | CH1 tampil di osiloskop; GUI menampilkan data sintetis |
| **Sel 8 Des** | WO-004: rakit kanal 2 (kaki) identik; buat klip & shroud | WO-005 selesai; WO-006: deteksi puncak & foot | WO-007: marker foot & garis Δt; WO-009: tulis Bab 2.4 (desain GUI) | Firmware stabil 5 menit |
| **Rab 9 Des** ✅ | WO-004: setel arus LED & gain, foto setup → Drive; WO-009: Bab 1.3–1.4 | WO-006: TDOA, MAD outlier, PWV; uji dgn sinyal sintetis | WO-007: angka PWV/HR/SD, grafik tren | **◆ G2 Hardware & Akuisisi Siap** |
| **Kam 10 Des** ✅ | WO-013: pasang sensor ke subjek, perbaiki noise | WO-013: sambungkan firmware → GUI; WO-006 selesai | WO-008: K1 (ADC→V), K2 (fs); WO-013 uji GUI live | Data live tampil di GUI |
| **Jum 11 Des** ✅ | WO-008: K3 zero-delay test, K5 ukur jarak | WO-013 selesai; bantu K3/K4 (generator Δt terprogram) | WO-007 selesai; WO-008: K4 Δt terprogram | **◆ G3 Sistem End-to-End** |
| Sab–Min 12–13 Des | *buffer (jika lab buka): kejar ketertinggalan* | *buffer* | *buffer* | — |

### Minggu 3 — Validasi, Penutupan & UAS

| Hari | Amanda (A) | Rahul (B) | Hanna (C) | Output akhir hari |
|---|---|---|---|---|
| **Sen 14 Des** ✅ | WO-008: K6 subjek (pasang sensor), K7 variasi posisi/cahaya; WO-010 tampil di video | WO-008: olah statistik; WO-009 Bab 4 analisis & limitasi | WO-008: tabel & grafik; WO-010 rekam video; WO-009 Bab 3 | **◆ G4 Data Lengkap** |
| **Sel 15 Des** ✅ | Proofread silang Bab 3–4 | WO-014: cek checklist, tag `v1.0-final`, siapkan draft email | WO-009 gabung & ekspor PDF (bookmark); WO-010 edit & upload video | **◆ G5 Freeze 15.00** — tidak ada perubahan setelah ini kecuali typo |
| **Rab 16 Des** ★ | Hadir UAS | **Kirim email saat UAS** | Hadir UAS, cek link video | Email terkirim ✔ |

---

## 6. Daftar Seluruh Work Order

| WO | Judul | PIC | Reviewer | Mulai | Target | Gate | Bergantung pada | Deliverable utama |
|---|---|---|---|---|---|---|---|---|
| [WO-001](../work-orders/02-in-progress/WO-001_setup-kolaborasi.md) | Setup repo, Drive & pembagian tugas | Rahul | — | 02/12 | 02/12 | M0 | — | Repo + Drive + peran |
| [WO-002](../work-orders/01-open/WO-002_studi-literatur.md) | Studi literatur & spesifikasi | Semua (Rahul) | semua | 02/12 | 03/12 | G1 | WO-001 | Spesifikasi final, ≥5 referensi |
| [WO-003](../work-orders/01-open/WO-003_desain-rangkaian.md) | Desain rangkaian 2 kanal, skematik, BOM | Amanda | Rahul | 03/12 | 04/12 | G1 | WO-002 | Skematik, Bode plot, BOM |
| [WO-011](../work-orders/01-open/WO-011_pengadaan-komponen.md) | Pengadaan komponen & alat | Amanda, Hanna | Rahul | 03/12 | 04/12 | G1 | WO-003 (draf BOM) | Komponen di tangan, daftar alat lab |
| [WO-005](../work-orders/01-open/WO-005_firmware-akuisisi.md) | Firmware akuisisi ADC simultan | Rahul | Amanda | 04/12 | 08/12 | G2 | WO-003 | `firmware/`, fs & skew terukur |
| [WO-012](../work-orders/01-open/WO-012_sinyal-sintetis.md) | Sinyal sintetis & generator uji Δt | Rahul, Hanna | Hanna | 04/12 | 07/12 | G2 | WO-002 | Data sintetis + firmware generator Δt |
| [WO-004](../work-orders/01-open/WO-004_rakit-hardware-optik.md) | Perakitan hardware & penyetelan optik | Amanda | Hanna | 07/12 | 09/12 | G2 | WO-003, WO-011 | Rangkaian jalan, klip & shroud, foto |
| [WO-006](../work-orders/01-open/WO-006_algoritma-tdoa.md) | Filter digital, deteksi foot, TDOA/PWV | Rahul | Hanna | 07/12 | 10/12 | G3 | WO-012 | `software/processing/` |
| [WO-007](../work-orders/01-open/WO-007_gui.md) | GUI Python real-time | Hanna | Rahul | 07/12 | 11/12 | G3 | WO-012 (WO-006 untuk angka) | `software/gui/`, screenshot |
| [WO-013](../work-orders/01-open/WO-013_integrasi-sistem.md) | Integrasi sistem end-to-end | Semua (Rahul) | semua | 10/12 | 11/12 | G3 | WO-004, WO-005, WO-006, WO-007 | Sistem jalan sensor → GUI |
| [WO-008](../work-orders/01-open/WO-008_kalibrasi-pengujian.md) | Kalibrasi & pengujian K1–K7 | Hanna (+semua) | Rahul | 10/12 | 14/12 | G4 | WO-004, WO-005 (K1–K3); WO-013 (K4–K7) | `calibration/`, tabel statistik |
| [WO-010](../work-orders/01-open/WO-010_video-demo.md) | Video demo | Hanna (+semua) | Rahul | 14/12 | 15/12 | G5 | WO-013 | Link video di Drive |
| [WO-009](../work-orders/01-open/WO-009_laporan-akhir.md) | Laporan akhir PDF | Hanna (+semua) | silang | 08/12 | 15/12 | G5 | semua WO teknis | PDF final + bookmark |
| [WO-014](../work-orders/01-open/WO-014_final-pengumpulan.md) | Final check & pengumpulan | Rahul | semua | 15/12 | 16/12 | M8 | WO-009, WO-010 | Tag `v1.0-final`, email terkirim |

---

## 7. Dependensi & Jalur Kritis

```mermaid
flowchart LR
    W1[WO-001 Setup] --> W2[WO-002 Literatur]
    W2 --> W3[WO-003 Desain rangkaian]
    W2 --> W12[WO-012 Sinyal sintetis]
    W3 --> W11[WO-011 Pengadaan]
    W3 --> W5[WO-005 Firmware]
    W11 --> W4[WO-004 Perakitan & optik]
    W12 --> W6[WO-006 Algoritma]
    W12 --> W7[WO-007 GUI]
    W4 --> W13[WO-013 Integrasi]
    W5 --> W13
    W6 --> W13
    W7 --> W13
    W13 --> W8[WO-008 Kalibrasi]
    W13 --> W10[WO-010 Video]
    W8 --> W9[WO-009 Laporan]
    W10 --> W9
    W9 --> W14[WO-014 Final & kirim]

    classDef crit fill:#ffd6d6,stroke:#c00,color:#000
    class W3,W11,W4,W13,W8,W9,W14 crit
```

**Jalur kritis (merah):** WO-003 → WO-011 → WO-004 → WO-013 → WO-008 → WO-009 → WO-014.
Keterlambatan 1 hari di jalur ini = keterlambatan pengumpulan. **Hardware (Amanda) adalah titik paling rawan** → bantu Amanda bila WO-004 tertinggal.

---

## 8. Jadwal Penulisan Laporan

Ditulis **bertahap** sejak 8 Des di Google Docs (`Drive/01_Laporan/`), bukan di malam terakhir. Maks. 8 halaman inti (Bab 1–4).

| Bagian | Penulis | Draf selesai | Alokasi halaman |
|---|---|---|---|
| Judul, anggota & pembagian tugas | Rahul | 08/12 | (di luar 8 hlm) |
| Bab 1.1 Latar belakang PWV | Hanna | 04/12 | 0.5 |
| Bab 1.2 Blok diagram | Hanna | 04/12 | 0.5 |
| Bab 1.3 Spesifikasi sensor · 1.4 DED rangkaian | Amanda | 09/12 | 1.5 |
| Bab 2.1 Setup & penempatan sensor | Amanda | 09/12 | 0.5 |
| Bab 2.2 Akuisisi · 2.3 Algoritma & TDOA | Rahul | 10/12 | 1.5 |
| Bab 2.4 GUI · 2.5 Prosedur kalibrasi | Hanna | 11/12 | 1 |
| Bab 3 Hasil & pembahasan (K1–K7) | Hanna + Rahul | 14/12 | 1.5 |
| Bab 4 Analisis & limitasi | Rahul + Amanda | 14/12 | 1 |
| Link video, daftar pustaka | Hanna | 15/12 | (di luar 8 hlm) |
| **Proofread silang & ekspor PDF** | Semua | **15/12 12.00** | — |

---

## 9. Rutinitas Harian & Komunikasi

| Waktu | Kegiatan |
|---|---|
| Awal sesi lab | **Stand-up 10 menit**: kemarin selesai apa, hari ini apa, ada hambatan? `git pull` |
| Selama sesi | Kerja di branch `wo-XXX-...`, commit kecil `[WO-XXX] ...` |
| Akhir sesi | Push + buka/update PR · isi Log Progres di WO · 1 baris di MASTER_PROJECT §10 · pindah folder WO bila status berubah |
| Gate (Jum 4, Rab 9, Jum 11, Sen 14, Sel 15) | Review 15 menit: lolos gate? jika tidak → §10 |

- **Jam lab SSTK:** _(isi)_ · **Grup chat:** _(isi)_ — dipakai untuk koordinasi singkat, keputusan teknis tetap dicatat di repo.
- **Review PR:** maksimal 1 hari setelah diminta. Rahul merge ke `main` setelah ada 1 approval.

---

## 10. Rencana Cadangan (Contingency)

| Pemicu | Tindakan cadangan | Batas putusan |
|---|---|---|
| Komponen belum ada saat G1 | Pakai 2 modul *Pulse Sensor* analog / modul PPG siap pakai yang identik; rangkaian filter tetap dibuat sebagai tahap tambahan | Jum 4 Des |
| Sinyal jari kaki terlalu lemah | Naikkan gain CH2 (catat & kompensasi), hangatkan kaki, perketat shroud; bila tetap gagal, konsultasi asisten untuk titik alternatif & catat sebagai limitasi | Rab 9 Des |
| Firmware tidak sanggup ≥ 500 Hz | Turunkan ke 250 Hz + interpolasi parabola di sekitar foot untuk resolusi sub-sampel | Sel 8 Des |
| Algoritma foot tidak stabil | Pakai cross-correlation / puncak turunan pertama sebagai metode utama, foot sebagai pembanding | Kam 10 Des |
| Integrasi gagal saat G3 | GUI jalan dari **data rekaman** (`data/raw/`), live demo menyusul; kalibrasi tetap jalan dengan data rekaman | Jum 11 Des |
| Anggota berhalangan | PIC cadangan = reviewer WO tersebut | Saat terjadi |
| Laporan > 8 halaman | Pindahkan detail ke lampiran, ringkas tabel | Sel 15 Des |

---

## 11. Hari-H UAS (16 Des)

- [ ] Bawa laptop yang sudah berisi PDF final + akses email (cek login sehari sebelumnya)
- [ ] PDF final sudah di Drive `01_Laporan/` dan repo `report/`
- [ ] Link video dicek dibuka dari akun lain (mode *Anyone with the link*)
- [ ] Draft email siap: ke alamat di panduan, **subjek** `IM_UAS_2_Pengukur Kecepatan Gelombang Pulsa (PWV) 2-Titik untuk Kekakuan Pembuluh Darah`, lampiran PDF
- [ ] **Kirim hanya saat UAS berlangsung** → screenshot bukti kirim → simpan di Drive, catat di History Log
- [ ] Pindahkan WO-014 ke `04-done/` 🎉
