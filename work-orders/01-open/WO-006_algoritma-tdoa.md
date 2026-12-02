# WO-006 — Algoritma Filter Digital, Deteksi Foot & TDOA/PWV

| Field | Isi |
|---|---|
| Status | OPEN |
| Revisi | Rev A |
| Prioritas | Tinggi |
| Assignee (PIC) | Rahul |
| Reviewer | Hanna |
| Milestone | G3 — lihat docs/PROJECT_PLAN.md |
| Kriteria rubrik | Ekstraksi Fitur |
| Dibuat | 2026-12-02 |
| Mulai | 2026-12-07 |
| Target selesai | 2026-12-10 |
| Branch Git | `wo-006-algoritma-tdoa` |
| Bergantung pada | WO-012 |

## 1. Tujuan
Implementasi ekstraksi fitur deterministik sesuai MASTER_PROJECT.md §3.4.

## 2. Lingkup Pekerjaan
- [ ] Bandpass zero-phase (filtfilt) identik 2 kanal
- [ ] Normalisasi amplitudo
- [ ] Deteksi puncak & foot (intersecting tangent)
- [ ] Pairing siklus, tolak outlier (MAD), median Δt
- [ ] PWV = ΔL/Δt (+ koreksi bias dari K3)
- [ ] Validasi dengan cross-correlation
- [ ] Kode → `software/processing/`, uji pakai data di `data/raw/`

## 3. Kriteria Selesai (Definition of Done)
- [ ] Hasil sama persis jika dijalankan ulang pada data yang sama (deterministik)
- [ ] Fungsi teruji dengan sinyal sintetis Δt diketahui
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
| A | 2026-12-02 | Rahul + Rakai | Dibuat (backlog awal); jadwal & PIC diisi sesuai PROJECT_PLAN v1.0 |
