import os
from math import gcd

SMALL = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    if n < 2:
        return False
    for p in SMALL:
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while not d & 1:
        d >>= 1
        s += 1
    for a in BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    # Pollard-Brent, deterministic start constants, batched gcd
    c = 1
    while True:
        y = 2
        m = 128
        g = r = q = 1
        x = ys = 2
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y if x > y else y - x) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys if x > ys else ys - x, n)
        if g != n:
            return g
        c += 1


def factor(n, out):
    if n == 1:
        return
    if is_prime(n):
        out.append(n)
        return
    # perfect square check (exact integer)
    r = int(n ** 0.5)
    for t in (r - 1, r, r + 1):
        if t > 1 and t * t == n:
            factor(t, out)
            factor(t, out)
            return
    d = rho(n)
    factor(d, out)
    factor(n // d, out)


def solve(x):
    out = []
    for p in SMALL:
        if x % p == 0:
            while x % p == 0:
                out.append(p)
                x //= p
    if x > 1:
        if x < 10201:
            out.append(x)
        else:
            tmp = []
            factor(x, tmp)
            tmp.sort()
            out.extend(tmp)
    return out


def main():
    d = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    od = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [f for f in os.listdir(d) if f.endswith(".in")]
    for f in names:
        with open(os.path.join(d, f)) as fh:
            data = fh.read().split()
        n = int(data[0])
        lines = [" ".join(map(str, solve(int(v)))) for v in data[1:1 + n]]
        with open(os.path.join(od, f[:-3] + ".out"), "w") as fo:
            fo.write("\n".join(lines) + "\n")


main()
