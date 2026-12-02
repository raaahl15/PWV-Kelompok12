# 📋 Work Orders — Kelompok 2 · Topik 12 (PWV)

> ⚠️ **Versi utama Work Order ada di Google Drive** → `IM_UAS_2_PWV/00_Work_Orders/` (Google Docs) dan status resminya di
> Google Sheet `00_Tracker_Proyek_Kelompok2`. Folder ini adalah **salinan arsip** yang disinkronkan integrator (Rahul).
> Panduan: [`docs/SISTEM_INTEGRASI.md`](../docs/SISTEM_INTEGRASI.md)

Folder ini adalah **papan kanban** pekerjaan kelompok. Status sebuah WO = folder tempat filenya berada.
Aturan lengkap: lihat [`MASTER_PROJECT.md` §6](../MASTER_PROJECT.md#6-sistem-work-order-wo).

```
01-open  ──▶  02-in-progress  ──▶  03-review  ──▶  04-done
                    ▲                  │               │
                    └──── revisi ──────┘◀── revisi baru ┘
```

## Cara pakai singkat
1. Ambil WO dari `01-open/`, isi *Assignee*, lalu pindahkan:
   `git mv work-orders/01-open/WO-005_firmware-akuisisi.md work-orders/02-in-progress/`
2. Kerja di branch `wo-XXX-...`, catat di bagian **Log Progres** WO.
3. Selesai → pindah ke `03-review/`, buka Pull Request, minta review.
4. Disetujui → pindah ke `04-done/`. Perlu revisi → kembali ke `02-in-progress/`, tambah baris *Riwayat Revisi* (Rev B, C, …).
5. WO baru: salin `_TEMPLATE_WO.md`, beri nomor berikutnya, tambahkan ke indeks di bawah.

## Indeks WO
(Urut sesuai jadwal. Timeline & Gantt lengkap: [`docs/PROJECT_PLAN.md`](../docs/PROJECT_PLAN.md))

| WO | Judul | PIC | Reviewer | Jadwal | Gate | Status | Rev |
|---|---|---|---|---|---|---|---|
| [WO-001](02-in-progress/WO-001_setup-kolaborasi.md) | Setup repo GitHub, Drive & pembagian tugas | Rahul | Rahul | 02/12 | M0 | IN PROGRESS (75%) | A |
| [WO-002](01-open/WO-002_studi-literatur.md) | Studi literatur PWV & spesifikasi | Semua (Rahul) | Semua | 02–03/12 | G1 | OPEN | A |
| [WO-003](01-open/WO-003_desain-rangkaian.md) | Desain rangkaian 2 kanal, skematik & BOM | Amanda | Rahul | 03–04/12 | G1 | OPEN | A |
| [WO-011](01-open/WO-011_pengadaan-komponen.md) | Pengadaan komponen & alat | Amanda, Hanna | Rahul | 03–04/12 | G1 | OPEN | A |
| [WO-005](01-open/WO-005_firmware-akuisisi.md) | Firmware akuisisi ADC simultan | Rahul | Amanda | 04–08/12 | G2 | OPEN | A |
| [WO-012](01-open/WO-012_sinyal-sintetis.md) | Sinyal sintetis & generator uji Δt | Rahul, Hanna | Hanna | 04–07/12 | G2 | OPEN | A |
| [WO-004](01-open/WO-004_rakit-hardware-optik.md) | Perakitan hardware & penyetelan optik | Amanda | Hanna | 07–09/12 | G2 | OPEN | A |
| [WO-006](01-open/WO-006_algoritma-tdoa.md) | Filter digital, deteksi foot, TDOA/PWV | Rahul | Hanna | 07–10/12 | G3 | OPEN | A |
| [WO-007](01-open/WO-007_gui.md) | GUI Python real-time | Hanna | Rahul | 07–11/12 | G3 | OPEN | A |
| [WO-013](01-open/WO-013_integrasi-sistem.md) | Integrasi sistem end-to-end | Semua (Rahul) | Semua | 10–11/12 | G3 | OPEN | A |
| [WO-008](01-open/WO-008_kalibrasi-pengujian.md) | Kalibrasi & pengujian K1–K7 | Hanna (+semua) | Rahul | 10–14/12 | G4 | OPEN | A |
| [WO-009](01-open/WO-009_laporan-akhir.md) | Laporan akhir PDF | Hanna (+semua) | Silang | 08–15/12 | G5 | OPEN | A |
| [WO-010](01-open/WO-010_video-demo.md) | Video demo | Hanna (+semua) | Rahul | 14–15/12 | G5 | OPEN | A |
| [WO-014](01-open/WO-014_final-pengumpulan.md) | Final check & pengumpulan | Rahul | Semua | 15–16/12 | M8 | OPEN | A |

> ⚠️ Saat memindahkan WO ke folder lain, **perbarui juga link & kolom Status** di tabel ini.
