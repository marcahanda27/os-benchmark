# Laporan Progres 1

**Proyek:** Benchmarking Performa Sistem Operasi (Linux vs Windows)
**Tanggal:** 6 Desember 2026
**Kelompok:** [isi nama kelompok]
**Anggota:**
1. [Nama 1] - [NIM]
2. [Nama 2] - [NIM]
3. [Nama 3] - [NIM]

**Repositori:** https://github.com/marcahanda27/os-benchmark

---

## 1. Latar Belakang

Sistem operasi memengaruhi kinerja perangkat keras secara langsung, mulai dari pengelolaan proses, memori, hingga akses disk. Linux dan Windows memiliki arsitektur kernel, penjadwal proses (scheduler), serta sistem berkas (file system) yang berbeda, sehingga performanya pada hardware yang sama dapat berbeda. Proyek ini bertujuan mengukur dan membandingkan perbedaan tersebut secara objektif.

## 2. Tujuan

- Membuat alat benchmark yang dapat dijalankan di Linux dan Windows dengan kode yang sama.
- Mengukur performa CPU, memori, disk, dan manajemen proses pada kedua sistem operasi.
- Menganalisis perbedaan hasil dan faktor penyebabnya.

## 3. Metodologi

Benchmark ditulis dalam Python (standard library saja) agar dapat dijalankan identik di kedua OS. Pengujian meliputi:

| Kategori | Pengujian | Satuan |
|---|---|---|
| CPU | Single-core (hash SHA-256 + kompresi zlib) | MB/s |
| CPU | Multi-core (seluruh core secara paralel) | MB/s |
| Memori | Salin blok 256 MB | GB/s |
| Disk | Sequential write (512 MB, dengan fsync) | MB/s |
| Disk | Sequential read | MB/s |
| Disk | Random write 4 KB | IOPS |
| File system | Buat dan hapus 5.000 file kecil | files/s |
| Proses | Waktu spawn proses baru | ms |

Setiap pengujian dijalankan berulang (default 3 kali) dan diambil nilai median untuk mengurangi pengaruh fluktuasi.

## 4. Kondisi Pengujian

Agar perbandingan adil, kondisi berikut akan diseragamkan:

- Hardware yang sama (dual boot atau perangkat yang sama).
- Versi Python yang sama di kedua OS.
- Power plan **High Performance** (Windows) dan governor **performance** (Linux).
- Perangkat dicolokkan ke charger dan aplikasi lain ditutup.
- Status antivirus/real-time protection dicatat.

**Spesifikasi perangkat uji:**

| Komponen | Keterangan |
|---|---|
| Model | [isi] |
| CPU | [isi] |
| RAM | [isi] |
| Penyimpanan | [isi, misalnya SSD NVMe 512 GB] |
| Versi Windows | [isi, misalnya Windows 11 23H2] |
| Distribusi Linux | [isi, misalnya Ubuntu 24.04 LTS] |

## 5. Progres yang Sudah Dikerjakan

- [x] Menentukan topik dan ruang lingkup pengujian.
- [x] Membuat repositori GitHub publik.
- [x] Membuat skrip benchmark lintas-platform (`os_bench.py`) beserta fitur perbandingan hasil (`compare`).
- [x] Menyusun metodologi dan daftar parameter pengujian.
- [ ] Menjalankan benchmark di Linux.
- [ ] Menjalankan benchmark di Windows.

## 6. Rencana Tahap Berikutnya

| Tahap | Kegiatan |
|---|---|
| Progres 2 | Menjalankan benchmark di Linux dan Windows, menyimpan hasil JSON ke folder `results/` |
| Progres 3 | Membandingkan hasil, membuat grafik, menganalisis penyebab perbedaan |
| Final | Menyusun kesimpulan dan laporan akhir |

## 7. Kendala

- [isi kendala yang dihadapi, atau tulis "Belum ada kendala berarti"]

## 8. Cara Menjalankan

```bash
# Jalankan di masing-masing OS
python os_bench.py run --out hasil_linux.json      # Linux
python os_bench.py run --out hasil_windows.json    # Windows

# Bandingkan hasil
python os_bench.py compare hasil_linux.json hasil_windows.json
```
