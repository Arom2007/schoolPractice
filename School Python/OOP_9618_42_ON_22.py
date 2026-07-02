class character:
    # private Name: string
    # private Xcoordinate, Ycoordinate: integer
    def __init__(self, cName, x, y):
        self.__Name = cName
        self.__xCoordinate = x
        self.__yCoordinate = y

    def getName(self):
        return self.__Name

    def getXcoordinate(self):
        return self.__xCoordinate

    def getYcoordinate(self):
        return self.__yCoordinate

    def changePosition(self, xChange, yChange):
        self.__xCoordinate += xChange
        self.__yCoordinate += yChange

# main program
gameChars = [] # gameChars:Array[0:9]: Of character
myFile = open("C:\\Users\\acer\\Downloads\\Characters.txt", "r")
while True:
    cName = myFile.readline().strip()
    if cName == "": break
    x = (myFile.readline().strip())
    y = (myFile.readline().strip())
    gameChars.append(character(cName, x, y))
myFile.close()


# searches for character in array and notes its index
charPos = -1 # charPos: integer
while True:
    cName = input("Enter name of character: ")
    for i in range(10):
        if cName == gameChars[i].getName():
            charPos = i
    if charPos != -1: break
    else: print("INVALID NAME")

# moving the selected character
while True:
    cMove = input("Enter move: ")
    if cMove.upper() == "A":
        gameChars[charPos].changePosition(-1, 0)
        break
    elif cMove.upper() == "S":
        gameChars[charPos].changePosition(0, -1)
        break
    elif cMove.upper() == "D":
        gameChars[charPos].changePosition(1, 0)
        break
    elif cMove.upper() == "W":
        gameChars[charPos].changePosition(0, 1)
        break
    else:
        print("INVALID MOVE")

# output new character position
print(f"{gameChars[charPos].getName()} has changed coordinates to X = {gameChars[charPos].getXcoordinate()} and "
      f"Y = {gameChars[charPos].getYcoordinate()}")