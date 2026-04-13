"""
Benchmarking Script

This script compares the performance of non-optimized
(dictionary-based) and optimized (NumPy-based) approaches.

It measures execution time for lookup operations.
"""

import time
from non_optimized import create_data as create_dict
from non_optimized import lookup_operations as dict_lookup

from optimized import create_data as create_array
from optimized import lookup_operations as array_lookup


def benchmark(n):
    """
    Runs benchmark for both implementations.

    Parameters:
        n (int): number of elements
    """

    print(f"\nRunning benchmark for size: {n}")

    # Non-Optimized
    dict_data = create_dict(n)
    start = time.time()
    dict_lookup(dict_data, n)
    end = time.time()
    dict_time = end - start

    print(f"Non-Optimized (Dictionary) Time: {dict_time:.6f} seconds")

    # Optimized
    array_data = create_array(n)
    start = time.time()
    array_lookup(array_data, n)
    end = time.time()
    array_time = end - start

    print(f"Optimized (NumPy Array) Time: {array_time:.6f} seconds")

    # Improvement
    improvement = ((dict_time - array_time) / dict_time) * 100
    print(f"Performance Improvement: {improvement:.2f}%")

    return dict_time, array_time


if __name__ == "__main__":
    sizes = [10000, 50000, 100000]

    for size in sizes:
        benchmark(size)