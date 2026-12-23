"""Read Ivan Bešević’s witnesses/M_51.txt on stdin. Use integer row operations."""
import sys


def determinant(rows):
    a = [list(row) for row in rows]
    n = len(a)
    sign = divisor = 1
    for k in range(n - 1):
        if not a[k][k]:
            pivot = next((i for i in range(k + 1, n) if a[i][k]), None)
            if pivot is None:
                return 0
            a[pivot], a[k] = a[k], a[pivot]
            sign *= -1
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j], rem = divmod(a[k][k]*a[i][j] - a[i][k]*a[k][j], divisor)
                assert rem == 0
            a[i][k] = 0
        divisor = a[k][k]
    return sign * a[-1][-1]


if __name__ == '__main__':
    lines = sys.stdin.read().splitlines()
    if len(lines) != 51 or any(len(r) != 51 or set(r) - set('+-') for r in lines):
        sys.exit('Expected 51 rows of 51 signs.')
    value = abs(determinant([[1 if c == '+' else -1 for c in r] for r in lines]))
    assert value == 2**98 * 3**29
    print('Absolute determinant', value)
    print('Divided by 2^50', value // 2**50)
