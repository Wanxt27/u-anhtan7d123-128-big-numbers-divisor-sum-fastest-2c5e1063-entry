import os
from math import gcd, isqrt, prod

_s = bytearray(b"\x01") * 1000
for _i in range(2, 32):
    if _s[_i]:
        _s[_i * _i:: _i] = b"\x00" * len(_s[_i * _i:: _i])
SMALL = [i for i in range(2, 1000) if _s[i]]
PRIMORIAL = prod(SMALL)


def prime(n):
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n, c):
    y, g, r, q = n % 97 + 2, 1, 1, 1
    while g == 1:
        x, q = y, 1
        for _ in range(r):
            y = (y * y + c) % n
        k = 0
        while k < r and g == 1:
            ys = y
            for _ in range(min(128, r - k)):
                y = (y * y + c) % n
                q = q * abs(x - y) % n
            g = gcd(q, n)
            k += 128
        r *= 2
    if g == n:
        g = 1
        while g == 1:
            ys = (ys * ys + c) % n
            g = gcd(abs(x - ys), n)
    return g


def factor(n, out):
    if n == 1:
        return
    if prime(n):
        out[n] = out.get(n, 0) + 1
        return
    s = isqrt(n)
    if s * s == n:
        factor(s, out)
        factor(s, out)
        return
    c, d = 1, n
    while d == n:
        d = rho(n, c)
        c += 1
    factor(d, out)
    factor(n // d, out)


def sigma(x):
    f, n = {}, x
    if gcd(n, PRIMORIAL) > 1:
        for p in SMALL:
            while n % p == 0:
                f[p] = f.get(p, 0) + 1
                n //= p
            if n == 1:
                break
    if n > 1:
        factor(n, f)
    t = 1
    for p, e in f.items():
        t *= (pow(p, e + 1) - 1) // (p - 1)
    return t


def main():
    inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        name = os.listdir(inp)[0]
        data = open(os.path.join(inp, name), "rb").read()
    except Exception:
        import sys
        data, name = sys.stdin.buffer.read(), "stdin.in"
    nums = list(map(int, data.split()))
    cache, lines = {}, []
    for x in nums[1:1 + nums[0]] if nums else []:
        if x not in cache:
            cache[x] = sigma(x)
        lines.append(str(cache[x]))
    text = "\n".join(lines) + ("\n" if lines else "")
    if name == "stdin.in" and not os.path.isdir(out):
        import sys
        sys.stdout.write(text)
    else:
        os.makedirs(out, exist_ok=True)
        base = name[:-3] if name.endswith(".in") else name
        with open(os.path.join(out, base + ".out"), "w") as fh:
            fh.write(text)


main()
