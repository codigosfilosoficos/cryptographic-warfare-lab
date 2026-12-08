
from math import isqrt
from time import perf_counter_ns


def trial_division(n: int):
    if n < 2:
        raise ValueError("N deve ser maior ou igual a 2")

    iterations = 0

    for divisor in range(2, isqrt(n) + 1):
        iterations += 1

        if n % divisor == 0:
            return (divisor, n // divisor), iterations

    return None, iterations


if __name__ == "__main__":
    n = int(input("Digite o numero N: "))

    start = perf_counter_ns()

    factors, iterations = trial_division(n)

    elapsed = (perf_counter_ns() - start) / 1_000_000

    print("\n--- RESULTADO ---")
    print(f"Modulo N: {n}")
    print(f"Tamanho: {n.bit_length()} bits")
    print(f"Digitos: {len(str(n))}")
    print(f"Fatores: {factors}")
    print(f"Iteracoes: {iterations}")
    print(f"Tempo: {elapsed:.6f} ms")
