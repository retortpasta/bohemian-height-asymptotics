"""Verify characteristic coefficients and tabulate the normalized maximum height."""

from itertools import permutations, product
from math import pi, sqrt


def polynomial_rows(limit):
    """Yield the first component of M(z)^n (1,0)^T in ascending degree."""
    top, bottom = [1], [0]
    yield top
    for _ in range(limit):
        # The second row of M is [1,1], the first row is [1+z,1].
        combined = [a + b for a, b in zip(top, bottom)]
        top = [a + b for a, b in zip(combined + [0], [0] + top)]
        bottom = combined + [0]
        yield top


def characteristic_coefficients(matrix):
    """Compute det(zI-A) by the signed permutation formula."""
    n = len(matrix)
    coefficients = [0] * (n + 1)
    for column_order in permutations(range(n)):
        inversions = sum(
            earlier > later
            for j, earlier in enumerate(column_order)
            for later in column_order[j + 1:]
        )
        term = [(-1) ** inversions]
        for i, j in enumerate(column_order):
            constant = -matrix[i][j]
            next_term = [constant * x for x in term]
            if i == j:
                next_term.append(0)
                for k, x in enumerate(term):
                    next_term[k + 1] += x
            term = next_term
        for k, x in enumerate(term):
            coefficients[k] += x
    return coefficients


def check_small_matrices(n, positive_row):
    """Test the positive extremizer and enumerate all normalized ternary cases."""
    upper = [(i, j) for i in range(n) for j in range(i, n)]
    matrix = [[int(i == j + 1) for j in range(n)] for i in range(n)]
    for i, j in upper:
        matrix[i][j] = -1
    assert characteristic_coefficients(matrix) == positive_row
    best = 0
    for values in product((-1, 0, 1), repeat=len(upper)):
        for (i, j), value in zip(upper, values):
            matrix[i][j] = value
        row = characteristic_coefficients(matrix)
        assert all(abs(a) <= b for a, b in zip(row, positive_row))
        best = max(best, *(abs(a) for a in row))
    assert best == max(positive_row)


# Constants from the logarithm of the dominant transfer eigenvalue.
MU = (1 - 1 / sqrt(5)) / 2
VARIANCE = 3 / (5 * sqrt(5))
LIMIT_C = 1 / sqrt(2 * pi * VARIANCE)
MODE_SHIFT = sqrt(5) / 5 - 17 / 30
D = 487 * sqrt(5) / 3240 - 2 / 3


def distance_to_mode(n):
    center = MU * n + MODE_SHIFT
    return abs(center - round(center))


def predicted_scaled_error(distance):
    return D + 0.5 - distance ** 2 / (2 * VARIANCE)


def main():
    sizes = {10, 50, 100, 500, 1000}
    # Maintain the consecutive Fibonacci numbers F_(2n), F_(2n+1)
    # using two ordinary Fibonacci steps between rows.
    fib_even, fib_odd = 0, 1
    print(f"Limit C = {LIMIT_C:.10f}")
    max_difference = 0
    print("n     peak k    height (n <= 50)          normalized height")
    for n, row in enumerate(polynomial_rows(max(sizes))):
        assert len(row) == n + 1 and sum(row) == fib_odd
        if 1 <= n <= 3:
            check_small_matrices(n, row)
        if n >= 100:
            scaled_error = n * ((max(row) / fib_odd) * sqrt(n + 1) / LIMIT_C - 1)
            prediction = predicted_scaled_error(distance_to_mode(n))
            max_difference = max(max_difference, abs(scaled_error - prediction))
        if n in sizes:
            height = max(row)
            peak = row.index(height)
            normalized = (height / fib_odd) * sqrt(n + 1)
            show_height = str(height) if n <= 50 else "..."
            print(f"{n:<5} {peak:<9} {show_height:<25} {normalized:.10f}")
        fib_even, fib_odd = fib_even + fib_odd, fib_even + 2 * fib_odd
    print(f"Max. absolute error of the scaled-error approximation"
          f" at 100 <= n <= 1000: {max_difference:.6g}")
    assert max_difference < 0.01
    print("Checked all normalized ternary matrices at n = 1, 2, 3")
    print("Checked the Fibonacci coefficient sums at 0 <= n <= 1000")


if __name__ == "__main__":
    main()
