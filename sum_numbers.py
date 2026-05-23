#!/usr/bin/env python3
"""
Script to calculate the sum of numbers from 1 to 100
"""

# Method 1: Using a loop
total = 0
for i in range(1, 101):
    total += i

print(f"Sum using loop: {total}")

# Method 2: Using the sum() function with range
total_sum = sum(range(1, 101))
print(f"Sum using sum(): {total_sum}")

# Method 3: Using the mathematical formula n*(n+1)/2
n = 100
formula_sum = n * (n + 1) // 2
print(f"Sum using formula: {formula_sum}")
