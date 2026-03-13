from multiprocessing import Pool, cpu_count
import sys


def check(x):
    return x if x in (1, 2) else x if pow(2, x, x) == 2 else None


if __name__ == "__main__":
    N = int(sys.argv[1])
    with Pool(cpu_count()) as p:
        for r in p.imap_unordered(
            check, range(1, N + 1), chunksize=min(10000, max(20, N // cpu_count()))
        ):
            if r:
                print(r)
