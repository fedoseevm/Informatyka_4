def SumaCyfr(x):
    suma = 0
    while x > 0:
        suma += x % 10
        x //= 10
    return suma


with open("./dane6.txt", "r") as file:
    numbers = list(map(str, file.readlines()))

podstawy = [0 for _ in range(11)]
n = 100
for number in numbers:
    p = 2
    sumaCyfr = SumaCyfr(int(number))
    for i in range(n):
        cyfra = int(number[i])
        if (cyfra >= p):
            p = cyfra + 1

    if SumaCyfr(int(podstawy[p])) < sumaCyfr:
        podstawy[p] = number

for i in range(2, 11):
    print(i, podstawy[i])

with open("zadanie6_2.txt", "w") as file:
    for i in range(2, 11):
        file.write(f"{i} {podstawy[i]}\n")