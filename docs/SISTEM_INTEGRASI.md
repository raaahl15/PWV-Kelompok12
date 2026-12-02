# 🔗 Sistem Kerja Terintegrasi Google Drive + GitHub

> Kelompok 2 · Topik 12 (PWV 2-Titik). Panduan ini untuk **semua anggota**, termasuk yang belum memakai GitHub.
> Versi 1.0 — 2026-12-02 · Disusun: Rahul (ketua) + Rakai

## 1. Prinsip: siapa menyimpan apa

| Isi | Tempat UTAMA | Siapa mengedit | Cadangan / salinan |
|---|---|---|---|
| **Work Order** (dokumen tugas, log progres, review) | **Drive** → `00_Work_Orders/` (Google Docs) | Semua anggota | Disalin ke repo `work-orders/` oleh Rahul |
| **Status WO, progres, History Log, Gantt** | **Drive** → `00_Tracker_Proyek_Kelompok2` (Google Sheet) | Semua anggota | Disalin ke repo oleh Rahul |
| **Kode** firmware & Python, skematik, data `.csv` kecil | **GitHub** | Rahul langsung; anggota lain lewat `00_Inbox_ke_GitHub/` | — |
| Konsep sistem & rencana (`MASTER_PROJECT`, `PROJECT_PLAN`) | **GitHub** | Rahul | Salinan Google Docs di Drive |
| Foto, video, data besar, referensi PDF | **Drive** (folder 02–05) | Semua anggota | Link dicatat di dokumen WO |
| Draft laporan | **Drive** `01_Laporan/` (Google Docs) | Semua anggota | PDF final juga masuk repo `report/` |

**Singkatnya:** urusan *koordinasi* (WO, status, log) di **Drive** supaya semua bisa ikut. Urusan *kode* di **GitHub**, supaya ada versioning. Rahul (integrator) menjembatani keduanya.

## 2. Struktur Drive

```
📁 IM_UAS_2_PWV/
├── 📊 00_Tracker_Proyek_Kelompok2   ← BUKA INI DULU: status WO, Gantt, History Log
├── 📄 00_MULAI_DI_SINI (panduan ini)
├── 📁 00_Work_Orders/               ← papan kanban (geser dokumen = ubah status)
│   ├── 📄 _TEMPLATE_WO (salin untuk WO baru)
│   ├── 📁 01-open/
│   ├── 📁 02-in-progress/
│   ├── 📁 03-review/
│   └── 📁 04-done/
├── 📁 00_Inbox_ke_GitHub/           ← taruh kode/skematik/CSV di sini, Rahul yang upload ke GitHub
├── 📁 01_Laporan/
├── 📁 02_Foto_Setup/
├── 📁 03_Video/
├── 📁 04_Data_Mentah_Besar/
├── 📁 05_Referensi/
├── 📁 99_Arsip/
├── 📄 MASTER_PROJECT (salinan dari GitHub)
└── 📄 PROJECT_PLAN (salinan dari GitHub)
```

## 3. Alur kerja untuk anggota (tanpa GitHub)

| Langkah | Yang dilakukan |
|---|---|
| **1. Lihat tugas** | Buka **Tracker** → tab *Work Orders* atau *Gantt*. Cari WO dengan nama kamu yang jadwalnya hari ini. |
| **2. Ambil WO** | Di `00_Work_Orders/01-open`, klik kanan dokumen WO → **Pindahkan** ke `02-in-progress`. Di Tracker, ubah **Status** jadi `IN PROGRESS`. |
| **3. Kerjakan** | Ikuti *Lingkup Pekerjaan* di dokumen WO, centang yang selesai. Foto/video → folder Drive 02/03, tempel linknya di bagian *Hasil* dokumen WO. |
| **4. File untuk GitHub** | Kode, skematik, CSV kecil → upload ke `00_Inbox_ke_GitHub/` dengan nama `YYYYMMDD_WO-XXX_nama-file.ext`. Tambah 1 baris di tab *Antrian ke GitHub* (isi tujuan folder repo, misal `firmware/`). |
| **5. Akhir sesi** | Isi *Log Progres* di dokumen WO · update kolom **Progres** & **Catatan terakhir** di Tracker · tambah 1 baris di tab **History Log**. |
| **6. Minta review** | Semua *Kriteria Selesai* tercentang → pindahkan dokumen ke `03-review`, Status `REVIEW`, kabari reviewer di grup. |
| **7. Direview** | Reviewer memberi **komentar** di dokumen (blok teks → *Sisipkan → Komentar*) dan mengisi tabel *Review*. Perlu revisi → dokumen kembali ke `02-in-progress`. |
| **8. Selesai** | Disetujui → pindahkan ke `04-done`, Status `DONE`, Progres `100%`. |

**Revisi setelah DONE:** jangan buat dokumen baru. Tambahkan baris **Rev B** di *Riwayat Revisi*, pindahkan kembali ke `02-in-progress`.
**WO baru:** buat salinan `_TEMPLATE_WO` (klik kanan → *Buat salinan*), beri nama `WO-015_judul`, taruh di `01-open`, tambah 1 baris di tab *Work Orders*.

## 4. Tugas sinkronisasi Rahul (integrator), tiap akhir hari lab

1. **Inbox → GitHub:** ambil file di `00_Inbox_ke_GitHub/`, commit ke folder tujuan (`[WO-XXX] tambah ...`), isi kolom *Status* = `Sudah di-commit` + hash commit di tab *Antrian ke GitHub*, pindahkan file Inbox ke `99_Arsip/`.
2. **Drive → GitHub (arsip):** salin isi dokumen WO yang berubah ke `work-orders/` di repo, dan ekspor tab *History Log* ke MASTER_PROJECT §10. Cukup setiap **gate** (4, 9, 11, 14, 15 Des) bila waktu sempit.
3. **GitHub → Drive:** jika `MASTER_PROJECT` / `PROJECT_PLAN` berubah, perbarui salinan Google Docs-nya di Drive (versi lama ke `99_Arsip/`).

> 💡 Rahul bisa minta **Rakai** mengerjakan sinkronisasi ini dalam satu perintah, misalnya: *"Kai, sinkronkan Drive dan GitHub."*

## 5. Aturan supaya tidak bentrok

1. **Status resmi = kolom Status di Tracker.** Folder dokumen WO harus selalu sama dengan kolom ini.
2. **1 WO dikerjakan 1 PIC.** Anggota lain membantu lewat komentar, bukan mengedit langsung isi WO orang lain.
3. **Kode tidak diedit di Drive.** File di `00_Inbox_ke_GitHub/` hanya titipan; versi resmi ada di GitHub.
4. **Jangan hapus apa pun.** Pindahkan ke `99_Arsip/`. Riwayat versi Google Docs bisa dilihat di *File → Histori versi*.
5. **Dokumen Drive di repo `work-orders/` adalah salinan.** Jika berbeda, **versi Drive yang berlaku**.
