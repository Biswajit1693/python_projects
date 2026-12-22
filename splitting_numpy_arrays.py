"""Splitting NumPy Arrays: np.split(), np.array_split(), np.hsplit(), np.vsplit()

Channel: Banker Who Codes | YouTube: @bankerwhocodes | Instagram: @bankerwhocodes_
Verified on Python 3.14.6 | NumPy 2.5.5
"""
import numpy as np

# 1. 1D Array — Why np.split(arr, 4) crashes with ValueError (6 % 4 != 0)
arr = np.array([1, 2, 3, 4, 5, 6])
try:
    print(np.split(arr, 4))
except ValueError as err:
    print("np.split(arr, 4) -> ValueError:", err)

# 2. np.split() — Equal chunks only (6 / 3 = 2)
print("np.split(arr, 3)      :", np.split(arr, 3))

# 3. np.array_split() — Handles uneven chunks safely (lengths 2, 2, 1, 1)
print("np.array_split(arr, 4):", np.array_split(arr, 4))

# 4. 2D Grid (2x4) — np.hsplit() splits horizontally across columns (axis=1)
grid = np.array([[1, 2, 3, 4],
                 [5, 6, 7, 8]])

left, right = np.hsplit(grid, 2)
print("np.hsplit left  (2,2) :\n", left)
print("np.hsplit right (2,2) :\n", right)

# 5. np.vsplit() — Splits vertically across rows (axis=0)
top, bot = np.vsplit(grid, 2)
print("np.vsplit top   (1,4) :\n", top)
print("np.vsplit bot   (1,4) :\n", bot)