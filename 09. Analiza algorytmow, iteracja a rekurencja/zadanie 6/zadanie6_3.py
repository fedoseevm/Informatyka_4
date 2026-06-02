with open("./dane6.txt", "r") as file:
    numbers = list(map(str, file.readlines()))

def CzyAntypalindrom(liczba, n):
    for i in range(n // 2):
        if int(liczba[i]) == int(liczba[n - i - 1]):
            return False
    return True

n = 100
licznik = 0
with open("zadanie6_3.txt", "w") as file:
    for number in numbers:
        if (CzyAntypalindrom(number, n)):
            print(number)
            file.write(number)
            licznik += 1
    print(licznik)
    file.write(str(licznik))