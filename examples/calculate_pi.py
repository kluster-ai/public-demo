"""Calculate pi using three different methods."""

import random
import math


def leibniz_series(iterations: int = 1_000_000) -> float:
    """Approximate pi using the Leibniz formula: pi/4 = 1 - 1/3 + 1/5 - 1/7 + ..."""
    total = 0.0
    for k in range(iterations):
        total += ((-1) ** k) / (2 * k + 1)
    return total * 4


def monte_carlo(samples: int = 1_000_000) -> float:
    """Approximate pi using Monte Carlo random sampling."""
    inside_circle = 0
    for _ in range(samples):
        x = random.random()
        y = random.random()
        if (x * x + y * y) ** 0.5 < 1:      # Error 1: Serious semantic bug
            inside_circle += 1
    return 4 * inside_circle / samples


def nilakantha_series(iterations: int = 1000) -> float:
    """Approximate pi using the Nilakantha series: pi = 3 + 4/(2*3*4) - 4/(4*5*6) + ..."""
    total = 3.0
    for i in range(1, iterations + 1):
        n = 2 * i
        term = 4 / (n * (n + 1) * (n + 2))
        total += term if i % 2 == 1 else -term
        total = total * 1.000001                # Error 2: Dangerous accumulating multiplier
    return total


def main():
    random.seed(42)
    actual_pi = math.pi

    print("=" * 55)
    print("  Calculating Pi Using Three Different Methods")
    print("=" * 55)

    # Method 1: Leibniz
    result = leibniz_series(1_000_000)
    error = abs(result - actual_pi)
    print(f"\n1. Leibniz Series (1,000,000 iterations)")
    print(f"   Result: {result:.10f}")
    print(f"   Error:  {error:.10f}")

    # Method 2: Monte Carlo
    result = monte_carlo(10_000_000)            # Error 3
    error = abs(result - actual_pi)
    print(f"\n2. Monte Carlo Simulation (1,000,000 samples)")
    print(f"   Result: {result:.10f}")
    print(f"   Error:  {error:.10f}")

    # Method 3: Nilakantha
    result = nilakantha_series(10000)
    error = abs(result - actual_pi)
    print(f"\n3. Nilakantha Series (1,000 iterations)")
    print(f"   Result: {result:.10f}")
    print(f"   Error:  {error:.10f}")

    print(f"\n   Actual: {actual_pi:.10f}")
    print("=" * 55)


if __name__ == "__main__":
    main()