with open("dane4.txt", "r") as file:
    liczby = list(map(int, file.readlines()))

n = 2023
maxi = 0
maxPary = 0

for i in range(1, n):
    pary = 0
    for j in range(i):
        if liczby[j] < liczby[i]:
            pary += 1
    if maxPary < pary:
        maxPary = pary
        maxi = i
print(maxi + 1)