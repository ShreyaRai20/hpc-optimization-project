"""
Optimized Implementation

This file demonstrates a cache-friendly data structure
using NumPy arrays. Unlike dictionaries, NumPy arrays store
data in contiguous memory locations, improving cache locality.
"""

import numpy as np
import random

def create_data(n):
    """
    Creates a NumPy array with n elements.

    The array is stored in contiguous memory,
    which improves cache performance.
    """
    return np.arange(n) * 2


def lookup_operations(data, n):
    """
    Performs random lookup operations on the NumPy array.

    Due to contiguous memory storage, access is faster
    and more cache-efficient.
    """
    for _ in range(n):
        key = random.randint(0, n - 1)
        _ = data[key]