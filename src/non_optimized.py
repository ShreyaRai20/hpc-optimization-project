"""
Non-Optimized Implementation

This file demonstrates a basic hash table implementation
using Python dictionaries. While dictionaries are efficient,
they do not guarantee contiguous memory allocation, which can
lead to poor cache performance in HPC scenarios.
"""

import random

def create_data(n):
    """
    Creates a dictionary with n elements.

    Each key maps to a value (key * 2).
    """
    data = {}
    for i in range(n):
        data[i] = i * 2
    return data


def lookup_operations(data, n):
    """
    Performs random lookup operations on the dictionary.

    This simulates real-world access patterns where
    memory locality is not guaranteed.
    """
    for _ in range(n):
        key = random.randint(0, n - 1)
        _ = data.get(key)