with open("dane/symbole.txt", "r") as file:
    max = 0
    maxStr = ""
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

        if max < number:
            max = number
            maxStr = line

print(max, maxStr, sep=" ")
