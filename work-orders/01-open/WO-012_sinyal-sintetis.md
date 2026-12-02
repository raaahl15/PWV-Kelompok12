# WO-012 — Sinyal Sintetis & Generator Uji Δt

| Field | Isi |
|---|---|
| Status | OPEN |
| Revisi | Rev A |
| Prioritas | Tinggi |
| Assignee (PIC) | Rahul, Hanna |
| Reviewer | Hanna |
| Milestone | G2 — lihat docs/PROJECT_PLAN.md |
| Kriteria rubrik | Ekstraksi Fitur / Kalibrasi |
| Dibuat | 2026-12-02 |
| Mulai | 2026-12-04 |
| Target selesai | 2026-12-07 |
| Branch Git | `wo-012-sinyal-sintetis` |
| Bergantung pada | WO-002 |

## 1. Tujuan
Menyediakan data uji tanpa menunggu hardware: (1) sinyal PPG sintetis 2 kanal dengan Δt diketahui untuk pengembangan algoritma & GUI, (2) generator pulsa 2 kanal dengan delay terprogram untuk uji kalibrasi K4.

## 2. Lingkup Pekerjaan
- [ ] Skrip Python pembuat PPG sintetis (HR, Δt, noise, drift dapat diatur) → `software/processing/synth.py`
- [ ] Simpan beberapa set data → `data/raw/synth_*.csv` (format sama dengan firmware)
- [ ] Sketch mikrokontroler kedua: keluaran 2 pulsa dengan delay 50/100/150/200 ms → `firmware/delay_generator/`
- [ ] Mode 'replay' file CSV ke GUI agar GUI bisa dites tanpa hardware

## 3. Kriteria Selesai (Definition of Done)
- [ ] Algoritma & GUI dapat dites dengan data sintetis
- [ ] Generator Δt siap dipakai di K4
- [ ] Hasil sudah di-push / link Drive sudah ditempel
- [ ] History Log di MASTER_PROJECT.md §10 sudah diisi

## 4. Hasil / Deliverable
| Hasil | Lokasi (path repo / link Drive) |
|---|---|
| | |

## 5. Log Progres
| Tanggal | Oleh | Catatan |
|---|---|---|
| | | |

## 6. Review & Catatan Revisi
| Tanggal | Reviewer | Komentar | Tindak lanjut |
|---|---|---|---|
| | | | |

## 7. Riwayat Revisi
| Rev | Tanggal | Oleh | Perubahan |
|---|---|---|---|
| A | 2026-12-02 | Rahul + Rakai | Dibuat sesuai PROJECT_PLAN v1.0 |
