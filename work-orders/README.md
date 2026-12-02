# 📋 Work Orders — Kelompok 2 · Topik 12 (PWV)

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
| WO | Judul | PIC | Milestone | Status | Rev |
|---|---|---|---|---|---|
| [WO-001](01-open/WO-001_setup-kolaborasi.md) | Setup repo GitHub, Drive & pembagian tugas | C / Rahul (pemilik repo) | M0 | OPEN | A |
| [WO-002](01-open/WO-002_studi-literatur.md) | Studi literatur PWV & spesifikasi | Semua (B) | M1 | OPEN | A |
| [WO-003](01-open/WO-003_desain-rangkaian.md) | Desain rangkaian 2 kanal, skematik & BOM | A | M1 | OPEN | A |
| [WO-004](01-open/WO-004_rakit-hardware-optik.md) | Perakitan hardware & penyetelan optik | A | M2 | OPEN | A |
| [WO-005](01-open/WO-005_firmware-akuisisi.md) | Firmware akuisisi ADC simultan | B | M3 | OPEN | A |
| [WO-006](01-open/WO-006_algoritma-tdoa.md) | Filter digital, deteksi foot, TDOA/PWV | B | M4 | OPEN | A |
| [WO-007](01-open/WO-007_gui.md) | GUI Python real-time | C | M5 | OPEN | A |
| [WO-008](01-open/WO-008_kalibrasi-pengujian.md) | Kalibrasi & pengujian K1–K7 | C (B) | M6 | OPEN | A |
| [WO-009](01-open/WO-009_laporan-akhir.md) | Laporan akhir PDF | C (semua) | M7 | OPEN | A |
| [WO-010](01-open/WO-010_video-demo.md) | Video demo | C (semua) | M7 | OPEN | A |

> ⚠️ Saat memindahkan WO ke folder lain, **perbarui juga link & kolom Status** di tabel ini.
