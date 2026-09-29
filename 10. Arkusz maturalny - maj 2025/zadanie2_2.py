with open("dane/symbole.txt") as file:
    table = []
    for line in file:
        table.append(line.strip())
# print(*table, sep="\n")

result = []
for i in range(len(table) - 2):
    for j in range(9):
        if table[i][j] == table[i][j + 1] and table[i][j] == table[i][j + 2]:
            ifSquare = True
            if table[i][j:j+3] != table[i + 1][j:j+3] or table[i][j:j+3] != table[i + 2][j:j + 3]:
                ifSquare = False
            if ifSquare:
                result.append((i + 2, j + 2))

print(len(result), end=" ")
for wynik in result:
    print(*wynik, sep=" ", end=" ")