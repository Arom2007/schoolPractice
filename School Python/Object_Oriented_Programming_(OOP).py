class pet:
    def __init__(self, pName, pOwn):
        self.__name = pName
        self.__owner = pOwn
    def displayAll(self):
        print("Name: " + self.__name + "\nOwner: " + self.__owner)
    def getName(self):
        return self.__name
    def setName(self, gName):
        self.__name = gName
    def speak(self):
        print("I am a pet!")

class dog(pet):
    def __init__(self, pName, pOwn, dBreed):
        super().__init__(pName, pOwn)
        self.__breed = dBreed
    def displayAll(self):
        super().displayAll()
        print("Breed: " + self.__breed)
    def speak(self):
        print("I am a dog. WOOF! WOOF!")

class cat(pet):
    def __init__(self, pName, pOwn, cCoat):
        super().__init__(pName, pOwn)
        self.__coat = cCoat
    def displayAll(self):
        super().displayAll()
        print("Coat: " + self.__coat)
    def speak(self):
        print("I am a cat. MEOW! MEOW!")

myPet = pet("Brownie", "Jack")
myPet.displayAll()
myPet.setName("Bruno")
print(myPet.getName(), " is my new name.")
myPet.speak()
print()

myDog = dog("Bingo", "Jim", "Pug")
myDog.displayAll()
myDog.setName("Lingo")
print(myDog.getName(), " is my new name.")
myDog.speak()
print()

