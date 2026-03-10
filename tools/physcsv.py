import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path
import sys


class PhysCSV:
    def __init__(self, path: Path) -> None:
        self.df = pd.read_csv(path)
        self.chunks = []

    def split_df(self, chunk_width: int) -> None:
        assert (
            chunk_width > 0
            and chunk_width <= len(self.df.columns)
            and len(self.df.columns) % chunk_width == 0
        ), "Invalid chunk width"
        cols = self.df.columns
        for i in range(0, len(self.df.columns), chunk_width):
            self.chunks.append(self.df[cols[i : i + chunk_width]].dropna())

    def gen_graph(self, chunk_idx: int, ignore_cols: list[int]) -> None:
        chunk = self.chunks[chunk_idx]
        x = chunk[chunk.columns[1]]
        for i in range(0, len(chunk.columns)):
            if i in ignore_cols:
                continue
            y = chunk[chunk.columns[i]]
            plt.plot(x, y, label=chunk.columns[i][:-5])
        plt.legend()
        plt.title(chunk.columns[0][-5:])
        plt.savefig(
            Path(Path.home(), "Downloads", f"{chunk.columns[0][-5:]}.pdf"), format="pdf"
        )
        plt.clf()


def main(path: Path, chunk_width: int, ignore_cols: list[int]) -> None:
    helper = PhysCSV(path)
    helper.split_df(chunk_width)
    for i in range(len(helper.chunks)):
        helper.gen_graph(i, ignore_cols)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python physcsv.py <path> <chunk_width> <ignore_cols>")
        sys.exit(1)

    main(Path(sys.argv[1]), int(sys.argv[2]), list(map(int, list(sys.argv[3]))))
