
from math import gcd
from time import perf_counter_ns


def pollard_rho(n: int, max_iterations=100000):

    if not 2 < n < 2**64:
        raise ValueError("Use numeros pequenos do laboratorio")

    if n % 2 == 0:
        return (2, n // 2), 1

    x = 2
    y = 2
    c = 1

    def f(value):
        return (value * value + c) % n

    for iterations in range(1, max_iterations + 1):

        x = f(x)
        y = f(f(y))

        d = gcd(abs(x - y), n)

        if d == n:
            return None, iterations

        if 1 < d < n:
            return tuple(sorted((d, n // d))), iterations

    return None, max_iterations


if __name__ == "__main__":

    n = int(input("Digite o numero N: "))

    start = perf_counter_ns()

    factors, iterations = pollard_rho(n)

    elapsed = (perf_counter_ns() - start) / 1_000_000

    print("\n--- RESULTADO ---")
    print("Algoritmo: Pollard's Rho")
    print(f"Modulo N: {n}")
    print(f"Tamanho: {n.bit_length()} bits")
    print(f"Digitos: {len(str(n))}")
    print(f"Fatores: {factors}")
    print(f"Iteracoes: {iterations}")
    print(f"Tempo: {elapsed:.6f} ms")
