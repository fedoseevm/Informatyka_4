with open("./dane6.txt", "r") as file:
    numbers = list(map(str, file.readlines()))

podstawy = [0 for _ in range(11)]
n = 100
for number in numbers:
    p = 2
    for i in range(n):
        cyfra = int(number[i])
        if (cyfra >= p):
            p = cyfra + 1
    podstawy[p] += 1

with open("zadanie6_1.txt", "w") as file:
    for i in range(2, 11):
        print(i, podstawy[i])
        file.write(f"{i} {podstawy[i]}\n")