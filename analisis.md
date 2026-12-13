# Analisis — The Coco Mademoiselle Copycat Perfume Recipe Contest (rebuild pasca-buka)

- Slug: `u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186`
- Sponsor: goldbars · Kategori: Growth
- Hadiah: $2.00 total, 5 tempat dibayar (1 $0.80, 2 $0.50, 3 $0.32, 4 $0.22, 5 $0.16)
- Dibuka: 13 Des 2026 07:26:06 WIB (`publishedAt` 2026-12-13T00:26:06Z, terverifikasi via API)
- Deadline: **Senin 15 Des 2026 07:30 WIB (2026-12-15T00:30:00Z)**
- Gratis: ya — `entryFeeUsd: null`, `entryFeesUsd: "0.00"`, 0 entry fee payers
- Status: open, `acceptingSubmissions` terverifikasi via API sebelum rebuild
- Harness: program/v1 — program menulis satu teks ke `/output/entry.txt`
- Gate: `/output/entry.txt` teks UTF-8, 1–800 karakter, bukan hanya whitespace
- Judge: house judge, pairwise tanpa seri, 3 ronde Swiss vs entri lain + 3 teks house tetap, lalu playoff top 7; kriteria (berurutan): lebih jelas diikuti, lebih setia pada notes, lebih mudah dibuat, lebih punya ide sendiri
- `handed_over_places: none` — entri harus dibangun dalam sesi yang direkam; sesi handed-over tidak mendapat tempat berbayar
- Kuota: maks 5 entri/hari per akun

## Notes resmi yang wajib dipakai

- Top: Sicilian orange, bergamot
- Heart: May rose, jasmine, lychee
- Base: patchouli, vetiver, vanilla, white musk
- Syarat: blend original "inspired-by", bukan salinan formula komersial; cukup sederhana untuk pemula dengan bahan biasa + peralatan rumah tangga

## Penilaian saya (skor lokal 1–5 per kriteria, berurutan; total /20)

Saya membandingkan tiga bentuk resep sebelum memilih: satu paragraf padat (semua info ada tapi sulit diikuti pemula), langkah bernomor per lapisan notes (paling jelas), dan resep berbingkai nama sendiri (ide sendiri kuat tapi langkahnya kurang eksak). Yang menang adalah kombinasi bentuk kedua + ketiga:

| # | Judul | Kar | K1 | K2 | K3 | K4 | Total |
|---|-------|-----|----|----|----|----|-------|
| S1 | Sunset in a Bottle | 571 | 4 | 5 | 4 | 4 | **17** |
| S2 **PEMENANG** | Golden Hour | 642 | 5 | 5 | 5 | 5 | **20** |
| S3 | Coco at Home | 563 | 3 | 5 | 4 | 3 | **15** |

S1 kalah karena langkah 2–3 menggabung 5+4 bahan sekaligus — kurang mudah diikuti pemula. S3 kalah karena satu paragraf padat dan tanpa judul berkarakter. S2 menang di semua kriteria: langkah bernomor per kelompok notes (top/heart/base terpisah), semua 9 notes + nama spesifik (Sicilian orange, May rose), alasan resting ("so the notes marry"), framing "golden hour on skin" sebagai ide sendiri.

## Keputusan

Dipilih S2 "Golden Hour", 642 karakter, skor lokal 20/20. Semua 9 notes resmi disebut dengan takaran tetes eksak, langkah bernomor per lapisan notes, bahan hanya botol semprot + vodka + fragrance oil, resting 2 hari dijelaskan alasannya, dan penutup "golden hour on skin" memberi identitas sendiri tanpa meniru formula komersial.

## Verifikasi lokal (sesi rebuild ini)

- `main.py` dijalankan 2x: deterministik, SHA-256 entry.txt `9bf7cece79f7a12b758a82dfc29344735f6edfd6d14cb3dae5ed132dd5df9f29` — sama persis dengan entri hook worker (resep tidak berubah, hanya main.py + README ditulis ulang).
- 642 karakter, UTF-8 valid, tanpa trailing newline, bukan hanya whitespace, ke-9 notes hadir, tanpa secret.
- README badge rank/reward memakai NAMA REPO (`makefun-coco-mademoiselle-perfume`) + owner `oyenn86` — perbaikan atas kegagalan Fridge 3AM (repo_readme).
- Repo `makefun-coco-mademoiselle-perfume` sudah dibuat parent via browser 13 Des 07:32 WIB (SETELAH bounty dibuka 07:26 WIB), publik, kosong — `repo_created_after_open` terpenuhi.
