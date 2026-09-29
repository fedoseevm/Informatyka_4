def fromDecToSymbol(number):
    result = ""
    symbols = "o+*"
    while number > 0:
        rest = number % 3
        number //= 3
        result = symbols[rest] + result
    return result


with open("dane/symbole.txt", "r") as file:
    suma = 0
    symbolsDict = {
        "o": "0",
        "+": "1",
        "*": "2"
    }
    for line in file:
        line = line.strip()
        convertion = ""
        for char in line:
            convertion += symbolsDict[char]
        number = int(convertion, 3)
        suma += number

print(suma, fromDecToSymbol(suma), sep=" ")