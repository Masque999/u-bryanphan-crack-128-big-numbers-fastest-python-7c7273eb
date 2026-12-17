import os
from math import gcd, isqrt

LIMIT = 10000
LIMIT_SQ = LIMIT * LIMIT
SEG_BITS = 2048


def build_segments():
    sieve = bytearray(b"\x01") * (LIMIT + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(LIMIT) + 1):
        if sieve[i]:
            start = i * i
            sieve[start:LIMIT + 1:i] = b"\x00" * (((LIMIT - start) // i) + 1)
    primes = [i for i in range(2, LIMIT + 1) if sieve[i]]
    segments = []
    subchunks = []
    chunk_primes = []
    chunk_prod = 1
    seg_prod = 1
    for p in primes:
        chunk_primes.append(p)
        chunk_prod *= p
        seg_prod *= p
        if chunk_prod > (1 << 62):
            subchunks.append((chunk_prod, chunk_primes))
            chunk_primes = []
            chunk_prod = 1
        if seg_prod.bit_length() > SEG_BITS:
            if chunk_primes:
                subchunks.append((chunk_prod, chunk_primes))
                chunk_primes = []
                chunk_prod = 1
            segments.append((seg_prod, subchunks, subchunks[0][1][0]))
            subchunks = []
            seg_prod = 1
    if chunk_primes:
        subchunks.append((chunk_prod, chunk_primes))
    if subchunks:
        segments.append((seg_prod, subchunks, subchunks[0][1][0]))
    return segments


SEGMENTS = build_segments()


def is_prime(n):
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    if n < 4294967296:
        bases = (2, 7, 61)
    else:
        bases = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
    for a in bases:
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
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y = 2
        r = 1
        g = 1
        x = 0
        ys = 0
        while g == 1:
            x = y
            q = 1
            k = 0
            cap = 32 if r < 2048 else 128
            while k < r and g == 1:
                ys = y
                lim = r - k
                if lim > cap:
                    lim = cap
                for _ in range(lim >> 2):
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                for _ in range(lim & 3):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += lim
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 2


def factor(x):
    factors = []
    m = x
    for seg_prod, subchunks, seg_min in SEGMENTS:
        if m == 1 or m < seg_min * seg_min:
            break
        if gcd(m, seg_prod) == 1:
            continue
        for sub_prod, primes in subchunks:
            if m == 1:
                break
            if gcd(m, sub_prod) == 1:
                continue
            for p in primes:
                if m % p == 0:
                    while m % p == 0:
                        factors.append(p)
                        m //= p
                    if m == 1:
                        break
    if m > 1:
        stack = [m]
        while stack:
            m = stack.pop()
            if m == 1:
                continue
            if m <= LIMIT_SQ or is_prime(m):
                factors.append(m)
                continue
            r = isqrt(m)
            if r * r == m:
                stack.append(r)
                stack.append(r)
                continue
            r = round(m ** (1.0 / 3.0))
            while r * r * r < m:
                r += 1
            while r * r * r > m:
                r -= 1
            if r * r * r == m:
                stack.append(r)
                stack.append(r)
                stack.append(r)
                continue
            d = rho(m)
            stack.append(d)
            stack.append(m // d)
    factors.sort()
    return " ".join(map(str, factors))


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = [f for f in os.listdir(in_dir) if f.endswith(".in")][0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read().split()
    nums = list(map(int, data[1:]))
    cache = {}
    lines = []
    for x in nums:
        ans = cache.get(x)
        if ans is None:
            ans = factor(x)
            cache[x] = ans
        lines.append(ans)
    text = "\n".join(lines) + "\n"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, name[:-3] + ".out")
    with open(out_path, "w") as f:
        f.write(text)
    with open(out_path) as f:
        assert f.read() == text


if __name__ == "__main__":
    main()
