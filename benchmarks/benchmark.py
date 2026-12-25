from pathlib import Path
from statistics import median
from time import perf_counter

from algorithms.sorting import insertion_sort, quick_sort
from algorithms.generators import (
    generate_random,
    generate_sorted,
    generate_reversed,
    generate_nearly_sorted,
    generate_duplicates,
)


SIZES = [100, 1000, 10000]
REPEATS = 5
SEED = 42

GENERATORS = {
    "Random": generate_random,
    "Sorted": generate_sorted,
    "Reversed": generate_reversed,
    "Nearly sorted": generate_nearly_sorted,
    "Duplicates": generate_duplicates,
}


def measure_time(sort_func, data, repeats=REPEATS):
    times = []

    for _ in range(repeats):
        arr = data.copy()

        start = perf_counter()
        sort_func(arr)
        end = perf_counter()
        times.append((end - start) * 1000)

    return median(times)


def run_benchmark():
    results = []

    for name, generator in GENERATORS.items():
        for size in SIZES:
            data = generator(size, seed=SEED)
            insertion_time = measure_time(insertion_sort, data)
            quick_time = measure_time(quick_sort, data)

            results.append(
                (name, size, insertion_time, quick_time)
            )
            print(
                f"{name:<15} n={size:<6} "
                f"Insertion: {insertion_time:.4f} ms  "
                f"Quick: {quick_time:.4f} ms"
            )

    return results


def save_report(results):
    reports_dir = Path(__file__).resolve().parent.parent / "reports"
    reports_dir.mkdir(exist_ok=True)

    report_path = reports_dir / "benchmark.md"
    with report_path.open("w", encoding="utf-8") as file:
        file.write("# Результаты benchmark\n\n")
        file.write(f"Количество повторов: {REPEATS}\n\n")
        file.write(f"Seed: {SEED}\n\n")
        file.write("Время представлено медианой в миллисекундах.\n\n")

        file.write(
            "| Тип массива | Размер | Insertion Sort, мс "
            "| Quick Sort, мс |\n"
        )
        file.write("|---|---:|---:|---:|\n")

        for name, size, insertion_time, quick_time in results:
            file.write(
                f"| {name} | {size} | "
                f"{insertion_time:.4f} | {quick_time:.4f} |\n"
            )
            
    print(f"\nОтчёт сохранён: {report_path}")


if __name__ == "__main__":
    results = run_benchmark()
    save_report(results)