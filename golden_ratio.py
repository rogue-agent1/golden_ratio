#!/usr/bin/env python3
"""Golden ratio — compute, visualize, and explore φ properties."""
import sys, math
PHI = (1 + math.sqrt(5)) / 2
def continued_fraction(n=20):
    val = 1.0
    for _ in range(n): val = 1 + 1/val
    return val
def fibonacci_ratio(n=20):
    a, b = 1, 1
    for _ in range(n): a, b = b, a+b
    return b/a
if __name__ == "__main__":
    print(f"φ = {PHI:.15f}")
    print(f"1/φ = {1/PHI:.15f}")
    print(f"φ² = {PHI**2:.15f} = φ+1 = {PHI+1:.15f}")
    print(f"Continued fraction (20): {continued_fraction(20):.15f}")
    print(f"Fibonacci ratio F(21)/F(20): {fibonacci_ratio(20):.15f}")
    # Golden spiral coordinates
    print("\nGolden spiral points:")
    for i in range(12):
        r = PHI ** (i * 2 / math.pi)
        theta = i * 2 * math.pi / PHI
        print(f"  ({r*math.cos(theta):7.2f}, {r*math.sin(theta):7.2f})")
