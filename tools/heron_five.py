"""Check the five triangles from Jandhyala, Hexagon 2612.07859v1, §4."""
from math import gcd, isqrt


def triangles():
    m = 55129906250269197309115
    n = 3552340753025002787691
    a, b, c, d = m+19*n, 5*m+18*n, 50*n-3*m, 19*m-60*n
    s = 703703*m*n
    for row in ((13167*m*a, 38500*n*b, 231*c*d),
                (1386*m*b, 36575*n*d, 2310*a*c),
                (3850*m*c, 13167*n*d, 2310*a*b),
                (456533*m*n, 450*a*d, 570*b*c),
                (69300*m*n, 1155*a*d, 1463*b*c)):
        sides = sorted(s-x for x in row)
        if sum(row) != s or gcd(*sides) != 1155:
            raise ValueError('Bad row or common divisor')
        yield tuple(x//1155 for x in sides)


def measure(sides):
    a, b, c = sorted(sides)
    p = a+b+c
    if a <= 0 or a+b <= c or p % 2 or gcd(a,b,c) != 1:
        raise ValueError('Expected a primitive triangle with even perimeter')
    s = p//2
    square = s*(s-a)*(s-b)*(s-c)
    area = isqrt(square)
    if area**2 != square:
        raise ValueError('Area is not integral')
    return p, area


if __name__ == '__main__':
    group = list(triangles())
    if len(set(group)) != 5 or len(set(map(measure, group))) != 1:
        raise ValueError('Check failed')
    for sides in group:
        print(*sides)
    print('Perimeter and area', *measure(group[0]))
