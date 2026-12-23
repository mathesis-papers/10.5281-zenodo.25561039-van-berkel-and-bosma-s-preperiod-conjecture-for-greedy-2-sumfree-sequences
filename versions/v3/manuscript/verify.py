"""Finite sumset identities for the strict greedy sequence with seeds f, 2kf+1."""
from itertools import combinations


def blocks(f, k):
    m = (6*k-1)*f+1
    rows = [set() for _ in range(4)]
    for j, row in enumerate(rows):
        row.add(f)
        if j >= 2 or (j == 1 and k == 1):
            row.add(f-1)
        if j == 1 and k >= 2:
            row.add((2*k-1)*f-1)
        if j >= 2:
            row.update((2*i+1)*f-1 for i in range(1, k))
        if j == 3:
            row.update((2*i+1)*f-2 for i in range(2, k))
        for i in range(k):
            base = 2*(k+i)*f
            lo = 2 if j >= 1 and i == 0 else 1
            hi = f - int(j >= 1) - int(j >= 2 and i >= 2)
            row.update(range(base+lo, base+hi+1))
        row.update([4*k*f+1, 4*k*f+2])
        for i in range(1, k):
            base = 2*(2*k+i)*f
            row.add(base+1)
            if j >= 1 or i == 1:
                row.add(base)
    return m, rows


def check(f, k):
    m, rows = blocks(f, k)
    g = 2*k*f+1
    assert min(rows[0]) == f and sorted(rows[0])[1] == g
    assert all(0 < min(b) <= max(b) < m for b in rows)
    for n in range(9):
        forbidden = set()
        for carry in (0, 1):
            for i in range((n-carry)//2+1):
                j = n-carry-i
                a, b = rows[min(i, 3)], rows[min(j, 3)]
                if i == j:
                    forbidden.update(x+y-carry*m for x, y in combinations(a, 2))
                else:
                    forbidden.update(x+y-carry*m for x in a for y in b)
        domain = set(range(g+1 if n == 0 else 0, m))
        assert forbidden & domain == domain - rows[min(n, 3)], (f, k, n)
    c = 3*f if k == 1 else 12*f if k == 2 else 2*m+(2*k-1)*f-2
    q = f+1 if k == 1 else 2*f+5 if k == 2 else (2*f+3)*k+4
    assert max(j*m+x for j in range(3) for x in rows[j]^rows[3]) == c
    assert sum(j*m+x <= c for j in range(3) for x in rows[j]) == q
    p = k*(f+2)
    assert len(rows[3]) == p
    terms = sorted(j*m+x for j in range(5) for x in rows[min(j, 3)])
    def gap(i):
        return terms[i]-terms[i-1]
    assert (gap(q), gap(q+p)) == ((f+1, f+2) if k == 1 else (2*f, 1))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions.")
    for f in range(5, 15):
        for k in range(1, 16):
            check(f, k)
    print("All nine block identities and gap checks agree at 150 parameter pairs.")
