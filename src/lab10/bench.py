from collections import deque
import csv
from pathlib import Path
import timeit
from src.lab10.linked_list import ll_prepend

try:
    from src.lab04.io_txt_csv import write_csv
except ImportError:
    write_csv = None


def bench_queue_pop(n: int) -> tuple[float, float]:
    """Сравнение n раз list.pop(0) против n раз deque.popleft()."""
    def run_list() -> None:
        arr = list(range(n))
        for _ in range(n):
            arr.pop(0)

    def run_deque() -> None:
        dq = deque(range(n))
        for _ in range(n):
            dq.popleft()

    t_list = timeit.timeit(run_list, number=1)
    t_deque = timeit.timeit(run_deque, number=1)
    return t_list, t_deque


def bench_prepend(n: int) -> tuple[float, float]:
    """Сравнение n раз list.insert(0, x) против n раз head = ll_prepend(head, x)."""
    def run_list() -> None:
        arr = []
        for i in range(n):
            arr.insert(0, i)

    def run_ll() -> None:
        head = None
        for i in range(n):
            head = ll_prepend(head, i)

    t_list = timeit.timeit(run_list, number=1)
    t_ll = timeit.timeit(run_ll, number=1)
    return t_list, t_ll


def save_bench_csv(path: str | Path, rows: list[list]) -> None:
    """Сохранить результаты бенчмарка в CSV через write_csv из ЛР4 или csv.writer."""
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    header = ["operation", "n", "list_sec", "fast_struct_sec", "speedup"]

    if write_csv is not None:
        write_csv(rows, file_path, header=header)
    else:
        with file_path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(header)
            writer.writerows(rows)


def main() -> None:
    sizes = [10_000, 100_000]
    csv_rows = []

    print(
        f"{'Операция':<28} | {'n':>8} | {'list (сек)':>11} | {'deque / ll (сек)':>16} | {'Во сколько раз':>14}"
    )
    print("-" * 88)

    for n in sizes:
        t_list, t_deque = bench_queue_pop(n)
        ratio_q = t_list / t_deque if t_deque > 0 else 0.0
        print(
            f"{'Очередь: pop(0) vs popleft':<28} | {n:>8} | {t_list:>11.5f} | {t_deque:>16.5f} | {ratio_q:>13.1f}x"
        )
        csv_rows.append(["queue_pop", n, round(t_list, 6), round(t_deque, 6), round(ratio_q, 2)])

    for n in sizes:
        t_list, t_ll = bench_prepend(n)
        ratio_ll = t_list / t_ll if t_ll > 0 else 0.0
        print(
            f"{'Вставка в начало: insert(0)':<28} | {n:>8} | {t_list:>11.5f} | {t_ll:>16.5f} | {ratio_ll:>13.1f}x"
        )
        csv_rows.append(["prepend", n, round(t_list, 6), round(t_ll, 6), round(ratio_ll, 2)])

    out_path = Path("data/lab10/bench.csv")
    save_bench_csv(out_path, csv_rows)
    print(f"\nРезультаты сохранены в {out_path}")


if __name__ == "__main__":
    main()
