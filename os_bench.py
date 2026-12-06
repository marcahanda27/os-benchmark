#!/usr/bin/env python3
"""
os_bench.py - Benchmark performa sistem operasi (Linux vs Windows)

Pemakaian:
  python os_bench.py run --out hasil_linux.json      # jalankan di Linux
  python os_bench.py run --out hasil_windows.json    # jalankan di Windows
  python os_bench.py compare hasil_linux.json hasil_windows.json

Hanya memakai standard library (Python 3.8+).
"""
import argparse, hashlib, json, multiprocessing as mp, os, platform
import random, shutil, statistics, subprocess, sys, tempfile, time, zlib

MB = 1024 * 1024


def median_time(fn, repeat):
    times = []
    for _ in range(repeat):
        t0 = time.perf_counter()
        fn()
        times.append(time.perf_counter() - t0)
    return statistics.median(times)


# ---------- unit kerja ----------
def _cpu_work(_=None):
    data = os.urandom(MB)
    h = hashlib.sha256()
    for _ in range(64):
        h.update(data)
    z = 0
    for _ in range(8):
        z += len(zlib.compress(data, 6))
    return z


def bench_cpu_single(repeat):
    t = median_time(_cpu_work, repeat)
    return 72 / t  # ~72 MB diproses per iterasi


def bench_cpu_multi(repeat):
    n = os.cpu_count() or 1

    def run():
        with mp.Pool(n) as p:
            p.map(_cpu_work, range(n))
    t = median_time(run, repeat)
    return 72 * n / t


def bench_memory(repeat):
    src = bytearray(256 * MB)
    t = median_time(lambda: bytes(src), repeat)
    return 256 / 1024 / t  # GB/s


def bench_disk_seq(tmp, repeat):
    path = os.path.join(tmp, "seq.bin")
    block = os.urandom(MB)
    size = 512

    def write():
        with open(path, "wb") as f:
            for _ in range(size):
                f.write(block)
            f.flush()
            os.fsync(f.fileno())

    def read():
        with open(path, "rb") as f:
            while f.read(MB):
                pass

    tw = median_time(write, repeat)
    tr = median_time(read, repeat)  # catatan: bisa terbantu page cache
    os.remove(path)
    return size / tw, size / tr


def bench_disk_random(tmp, repeat):
    path = os.path.join(tmp, "rand.bin")
    fsize, ops = 256 * MB, 20000
    with open(path, "wb") as f:
        f.truncate(fsize)
    block = os.urandom(4096)
    offsets = [random.randrange(0, fsize // 4096) * 4096 for _ in range(ops)]

    def run():
        with open(path, "r+b", buffering=0) as f:
            for off in offsets:
                f.seek(off)
                f.write(block)
            os.fsync(f.fileno())

    t = median_time(run, repeat)
    os.remove(path)
    return ops / t  # IOPS 4K


def bench_small_files(tmp, repeat):
    d = os.path.join(tmp, "small")
    n = 5000

    def run():
        os.makedirs(d, exist_ok=True)
        for i in range(n):
            with open(os.path.join(d, f"f{i}.txt"), "wb") as f:
                f.write(b"x" * 4096)
        shutil.rmtree(d)

    return n / median_time(run, repeat)


def bench_spawn(repeat):
    def run():
        for _ in range(30):
            subprocess.run([sys.executable, "-c", "pass"], check=True)
    return median_time(run, repeat) / 30 * 1000  # ms per proses


# ---------- runner ----------
def run_all(args):
    r = args.repeat
    tmp = tempfile.mkdtemp(prefix="osbench_", dir=args.dir)
    res = {}

    def add(name, val, unit, higher=True):
        res[name] = {"value": round(val, 3), "unit": unit, "higher_better": higher}
        print(f"  {name:<22} {val:>12.2f} {unit}")

    print(f"Sistem: {platform.platform()} | CPU core: {os.cpu_count()} | Python {platform.python_version()}")
    print(f"Folder uji: {tmp}\n")
    try:
        add("cpu_single", bench_cpu_single(r), "MB/s")
        add("cpu_multi", bench_cpu_multi(r), "MB/s")
        add("memory_copy", bench_memory(r), "GB/s")
        w, rd = bench_disk_seq(tmp, r)
        add("disk_seq_write", w, "MB/s")
        add("disk_seq_read", rd, "MB/s")
        add("disk_rand4k_write", bench_disk_random(tmp, r), "IOPS")
        add("small_files", bench_small_files(tmp, r), "files/s")
        add("process_spawn", bench_spawn(r), "ms", higher=False)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    out = {
        "info": {
            "os": platform.platform(),
            "machine": platform.machine(),
            "cpu_count": os.cpu_count(),
            "python": platform.python_version(),
            "repeat": r,
        },
        "results": res,
    }
    with open(args.out, "w") as f:
        json.dump(out, f, indent=2)
    print(f"\nTersimpan: {args.out}")


def compare(args):
    a = json.load(open(args.a))
    b = json.load(open(args.b))
    print(f"A = {a['info']['os']}\nB = {b['info']['os']}\n")
    print(f"{'Tes':<20}{'A':>12}{'B':>12}  {'Unit':<8}{'Pemenang':<10}{'Selisih'}")
    print("-" * 72)
    for k, va in a["results"].items():
        if k not in b["results"]:
            continue
        x, y = va["value"], b["results"][k]["value"]
        hi = va["higher_better"]
        best = "A" if (x > y) == hi else "B"
        ratio = (max(x, y) / min(x, y)) if min(x, y) else float("inf")
        print(f"{k:<20}{x:>12.2f}{y:>12.2f}  {va['unit']:<8}{best:<10}{ratio:.2f}x")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("run")
    p.add_argument("--out", default="hasil.json")
    p.add_argument("--repeat", type=int, default=3)
    p.add_argument("--dir", default=None, help="folder uji (default: temp OS)")
    p.set_defaults(fn=run_all)
    c = sub.add_parser("compare")
    c.add_argument("a")
    c.add_argument("b")
    c.set_defaults(fn=compare)
    a = ap.parse_args()
    a.fn(a)
