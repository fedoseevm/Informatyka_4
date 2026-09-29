def przestaw2(n):
    w = 0
    k = 0
    mnoznik = 1
    while n > 9:
        r = n % 100
        a = r // 10
        b = r % 10

        w += (a + 10 * b) * mnoznik
        n = n // 100
        k += 2
        mnoznik *= 100

    if n > 0:
        w += n * mnoznik
    return w

print(przestaw2(2140657))