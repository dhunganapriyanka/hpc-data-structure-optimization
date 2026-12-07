"""Compare identical searches using a fixed random seed and median timings."""
import csv
import platform
import random
import statistics
import sys
import time
import tracemalloc
from baseline import linear_search
from optimized import build_index, indexed_search


def measure(function):
    start = time.perf_counter()
    result = function()
    return time.perf_counter() - start, result


def benchmark(size):
    rng = random.Random(42)
    # Sparse IDs prevent direct array indexing; values model sensor readings.
    records = [(3 * i + 7, i / 10) for i in range(size)]
    queries = [records[rng.randrange(size)][0] for _ in range(90)] + [-1] * 10
    rng.shuffle(queries)
    build, index = measure(lambda: build_index(records))
    baseline = lambda: [linear_search(records, key) for key in queries]
    optimized = lambda: [indexed_search(index, key) for key in queries]
    assert baseline() == optimized()
    slow, fast = [], []
    for trial in range(5):
        if trial % 2 == 0:
            slow.append(measure(baseline)[0])
            fast.append(measure(optimized)[0])
        else:
            fast.append(measure(optimized)[0])
            slow.append(measure(baseline)[0])
    # Measure additional index allocation separately from timing.
    tracemalloc.start()
    extra = build_index(records)
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    del extra
    a, b = statistics.median(slow), statistics.median(fast)
    return dict(records=size, linear_s=a, indexed_s=b, build_s=build,
                speedup=a / b, total_speedup=a / (build + b),
                list_container_mib=sys.getsizeof(records)/2**20,
                dict_container_mib=sys.getsizeof(index)/2**20,
                index_peak_mib=peak/2**20)


def main():
    print(platform.platform(), '| Python', platform.python_version())
    print('100 queries per batch; median of 5 trials; 90 hits and 10 misses')
    rows = []
    for size in (1000, 10000, 100000, 1000000):
        r = benchmark(size)
        rows.append(r)
        print(f'{size:>9,} | linear {r["linear_s"]:.6f}s | indexed {r["indexed_s"]:.6f}s | build {r["build_s"]:.6f}s | {r["speedup"]:.1f}x | peak index {r["index_peak_mib"]:.3f} MiB')
    with open('results.csv', 'w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


if __name__ == '__main__':
    main()
