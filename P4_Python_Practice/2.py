def RecursiveVowel(value):
    if len(value) == 0:
        return 0
    else:
        FC = value[0].lower()
        if FC == "a" or FC == "e" or FC == "i" or FC == "o" or FC == "u":
            return 1 + RecursiveVowel(value[1:len(value)])
        else:
            return RecursiveVowel(value[1:len(value)])

b = RecursiveVowel("Aeroplane")
print(b)