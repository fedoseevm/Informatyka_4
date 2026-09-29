def NWD(a, b):
    while b > 0:
        a, b = b, a % b
    return a

with open('dane/dron.txt', 'r') as file:
    counter = 0
    for line in file:
        a, b = list(map(int, line.split()))
        nwd = NWD(abs(a), abs(b))
        if nwd > 1:
            counter += 1

print(counter)