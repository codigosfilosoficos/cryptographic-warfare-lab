
from math import isqrt
from time import perf_counter_ns


def fermat(n: int):
    if n < 2:
        raise ValueError("N deve ser maior ou igual a 2")

    if n % 2 == 0:
        return (2, n // 2), 1

    a = isqrt(n)

    if a * a < n:
        a += 1

    iterations = 0

    while True:
        iterations += 1

        b_squared = a * a - n
        b = isqrt(b_squared)

        if b * b == b_squared:
            return (a - b, a + b), iterations

        a += 1


if __name__ == "__main__":
    n = int(input("Digite o numero N: "))

    start = perf_counter_ns()

    factors, iterations = fermat(n)

    elapsed = (perf_counter_ns() - start) / 1_000_000

    print("\n--- RESULTADO ---")
    print(f"Algoritmo: Fermat")
    print(f"Modulo N: {n}")
    print(f"Tamanho: {n.bit_length()} bits")
    print(f"Digitos: {len(str(n))}")
    print(f"Fatores: {factors}")
    print(f"Iteracoes: {iterations}")
    print(f"Tempo: {elapsed:.6f} ms")
