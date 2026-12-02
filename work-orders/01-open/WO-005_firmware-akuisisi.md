# WO-005 — Firmware Akuisisi ADC Simultan 2 Kanal

| Field | Isi |
|---|---|
| Status | OPEN |
| Revisi | Rev A |
| Prioritas | Tinggi |
| Assignee (PIC) | B |
| Reviewer | _(isi)_ |
| Milestone | M3 |
| Kriteria rubrik | Ekstraksi Fitur |
| Dibuat | 2026-12-02 |
| Target selesai | _(isi)_ |
| Branch Git | `wo-005-firmware-akuisisi` |
| Bergantung pada | WO-003 |

## 1. Tujuan
Membuat firmware sampling 2 kanal dengan timer interrupt (≥ 500 Hz/kanal) dan streaming serial bertimestamp.

## 2. Lingkup Pekerjaan
- [ ] Sampling via timer interrupt, bukan `delay()`
- [ ] Format serial `t_us,ch1,ch2\n` ≥ 115200 baud
- [ ] Ukur fs aktual & jitter (uji K2)
- [ ] Ukur jeda baca CH1→CH2 (skew multiplexer)
- [ ] Kode → `firmware/`

## 3. Kriteria Selesai (Definition of Done)
- [ ] Data stabil 5 menit tanpa sampel hilang
- [ ] fs aktual & skew tercatat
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
| A | 2026-12-02 | Ketua | Dibuat (backlog awal) |
