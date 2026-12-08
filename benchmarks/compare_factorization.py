
import csv

from pathlib import Path
from statistics import mean, median
from time import perf_counter_ns

from cryptanalysis.factorization.trial_division import trial_division
from cryptanalysis.factorization.fermat import fermat
from cryptanalysis.factorization.pollard_rho import pollard_rho


REPETITIONS = 101
WARMUP = 5

ALGORITHMS = {
    "Trial Division": trial_division,
    "Fermat": fermat,
    "Pollard Rho": pollard_rho,
}

DATASET = [
    (7, 11),
    (53, 61),
    (10007, 10009),
    (5003, 20011),
]


def benchmark(name, algorithm, p, q):

    n = p * q
    times = []
    iteration_counts = []

    for _ in range(WARMUP):
        algorithm(n)

    for _ in range(REPETITIONS):

        start = perf_counter_ns()

        factors, iterations = algorithm(n)

        elapsed = perf_counter_ns() - start

        if factors is None or sorted(factors) != sorted((p, q)):
            raise RuntimeError(
                f"Falha na fatoracao: {name}, N={n}"
            )

        times.append(elapsed)
        iteration_counts.append(iterations)

    return {
        "algorithm": name,
        "n": n,
        "bits": n.bit_length(),
        "prime_gap": abs(p - q),
        "repetitions": REPETITIONS,
        "median_iterations": median(iteration_counts),
        "min_ns": min(times),
        "mean_ns": round(mean(times), 2),
        "median_ns": median(times),
        "max_ns": max(times),
    }


def main():

    results = []

    for p, q in DATASET:
        for name, algorithm in ALGORITHMS.items():

            result = benchmark(name, algorithm, p, q)
            results.append(result)

            print(
                f"{name:15} | "
                f"N={result['n']:10} | "
                f"Bits={result['bits']:2} | "
                f"Iter={result['median_iterations']:5} | "
                f"Mediana={result['median_ns']:10} ns"
            )

    output = Path("benchmarks/results/factorization.csv")
    output.parent.mkdir(parents=True, exist_ok=True)

    with output.open("w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=list(results[0].keys())
        )

        writer.writeheader()
        writer.writerows(results)

    print(f"\nResultados exportados: {output}")


if __name__ == "__main__":
    main()
