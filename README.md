# os-benchmark

Benchmark performa sistem operasi: **Linux vs Windows**.

Proyek ini berisi skrip Python lintas-platform untuk mengukur performa CPU, memori, disk, sistem berkas, dan manajemen proses, lalu membandingkan hasilnya antara Linux dan Windows pada hardware yang sama.

## Anggota Kelompok

1. [Nama 1] - [NIM]
2. [Nama 2] - [NIM]
3. [Nama 3] - [NIM]

## Cara Menjalankan

Butuh Python 3.8 atau lebih baru (tanpa library tambahan).

```bash
# Linux
python3 os_bench.py run --out hasil_linux.json

# Windows
python os_bench.py run --out hasil_windows.json

# Bandingkan hasil
python os_bench.py compare hasil_linux.json hasil_windows.json
```

## Pengujian

| Kategori | Pengujian | Satuan |
|---|---|---|
| CPU | Single-core dan multi-core (SHA-256 + zlib) | MB/s |
| Memori | Salin blok 256 MB | GB/s |
| Disk | Sequential read/write, random write 4 KB | MB/s, IOPS |
| File system | Buat dan hapus 5.000 file kecil | files/s |
| Proses | Waktu spawn proses baru | ms |

## Struktur Repositori

```
os-benchmark/
├── README.md
├── os_bench.py
└── laporan/
    └── progres-1.md
```

## Laporan Progres

- [Progres 1](laporan/progres-1.md)
