#!/usr/bin/env python3
"""
pi_script_calculator.py
Simple π calculator with multiple methods:
- Gregory–Leibniz series
- Ramanujan fast-converging series
- Continued fraction (Tama π chart style)
"""

import math

def pi_gregory_leibniz(n_terms: int) -> float:
    """
    π/4 = Σ_{n=0}^{∞} (-1)^n / (2n+1)
    """
    s = 0.0
    for n in range(n_terms):
        s += ((-1.0) ** n) / (2 * n + 1)
    return 4.0 * s


def pi_ramanujan(n_terms: int) -> float:
    """
    1/π = (2√2 / 9801) Σ_{n=0}^{∞} [(4n)! / (n!)^4] * (1103 + 26390n) / 396^(4n)
    Very fast convergence.
    """
    factor = 2 * math.sqrt(2) / 9801
    s = 0.0
    for n in range(n_terms):
        num = math.factorial(4 * n)
        den = (math.factorial(n) ** 4) * (396 ** (4 * n))
        s += num * (1103 + 26390 * n) / den
    return 1.0 / (factor * s)


def pi_continued_fraction(n_layers: int) -> float:
    """
    π ≈ 3 + 1^2 / (6 + 3^2 / (6 + 5^2 / (6 + ...)))
    Truncated at n_layers deviation layers.
    """
    # Build from the bottom up
    val = 6.0
    # layers: D_n = (2n+1)^2, n = n_layers-1 down to 0
    for n in reversed(range(n_layers)):
        Dn = (2 * n + 1) ** 2
        val = 6.0 + Dn / val
    return 3.0 + 1.0 ** 2 / val


def main():
    print("π Script Calculator")
    print("-------------------")
    print("Choose method:")
    print("1) Gregory–Leibniz series")
    print("2) Ramanujan series (fast)")
    print("3) Continued fraction (Tama-style)")

    choice = input("Method [1/2/3]: ").strip()
    if choice not in {"1", "2", "3"}:
        print("Invalid choice.")
        return

    n = int(input("Number of terms/layers (e.g. 10, 100, 1000): ").strip())

    if choice == "1":
        approx = pi_gregory_leibniz(n)
        label = "Gregory–Leibniz"
    elif choice == "2":
        approx = pi_ramanujan(n)
        label = "Ramanujan"
    else:
        approx = pi_continued_fraction(n)
        label = "Continued fraction (Tama-style)"

    print(f"\nMethod: {label}")
    print(f"Terms/Layers: {n}")
    print(f"Approx π: {approx:.15f}")
    print(f"math.pi:  {math.pi:.15f}")
    print(f"Error:    {abs(approx - math.pi):.3e}")


if __name__ == "__main__":
    main()
