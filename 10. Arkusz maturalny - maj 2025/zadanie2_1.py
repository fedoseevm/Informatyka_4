with open("dane/symbole.txt") as file:
    for line in file:
        line = line.strip()
        ifPalindrome = True
        for char in range(len(line) // 2):
            if line[char] != line[-char - 1]:
                ifPalindrome = False
                break
        if ifPalindrome:
            print(line)
