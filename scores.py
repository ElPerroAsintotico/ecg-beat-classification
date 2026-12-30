"""Recompute the original test metrics from aggregate confusion matrices."""

from typing import TypeAlias

Row: TypeAlias = tuple[int, int, int]
Matrix: TypeAlias = tuple[Row, Row, Row]
# Rows: true label. Columns: predicted label. Both follow N, S, V.
RNN: Matrix = ((5629, 9, 19), (12, 27, 2), (12, 0, 296))
LSTM: Matrix = ((5645, 4, 8), (12, 29, 0), (9, 2, 297))


def accuracy(matrix: Matrix) -> float:
    return sum(row[i] for i, row in enumerate(matrix)) / sum(map(sum, matrix))


def recall(matrix: Matrix, label: int) -> float:
    return matrix[label][label] / sum(matrix[label])


if __name__ == "__main__":
    for name, counts in [("RNN", RNN), ("LSTM", LSTM)]:
        print(f"{name} accuracy: {accuracy(counts):.2%}")
        for index, label in enumerate("NSV"):
            hits = counts[index][index]
            total = sum(counts[index])
            print(f"  {label} recall: {hits}/{total} = {recall(counts, index):.2%}")
