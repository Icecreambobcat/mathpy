from multiprocessing import Pool, cpu_count
import sys


def chunk(start, end):
    return [x for x in range(start, end) if pow(2, x, x) == 2 or x in (1, 2)]


def main(N: int):
    workers = cpu_count()

    step = N // workers
    ranges = [
        (i * step + 1, (i + 1) * step if i < workers - 1 else N + 1)
        for i in range(workers)
    ]

    with Pool(workers) as p:
        results = p.starmap(chunk, ranges)

    print([x for r in results for x in r])


if __name__ == "__main__":
    main(int(sys.argv[1]))
