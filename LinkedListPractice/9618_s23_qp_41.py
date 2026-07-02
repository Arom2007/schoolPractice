# Question 2
class Vehicle:
    def __init__(self, id, maxspeed, increaseamount):
        self.__ID = id
        self.__MaxSpeed = maxspeed
        self.__CurrentSpeed = 0
        self.__IncreaseAmount = increaseamount
        self.__HorizontalPosition = 0

    def GetCurrentSpeed(self):
        return self.__CurrentSpeed
    def GetIncreaseAmount(self):
        return self.__IncreaseAmount
    def GetHorizontalPosition(self):
        return self.__HorizontalPosition
    def GetMaxSpeed(self):
        return self.__MaxSpeed
    
    def SetCurrentSpeed(self,setspeed):
        self.__CurrentSpeed = setspeed
    def SetHorizontalPosition(self, setpos):
        self.__HorizontalPosition = setpos


    def IncreaseSpeed(self):
        self.__CurrentSpeed += self.__IncreaseAmount
        self.__HorizontalPosition += self.__CurrentSpeed


class Helicopter(Vehicle):
    def __init__(self, id, maxspeed, increaseamount, verticalchange, maxheight):
        super().__init__(id, maxspeed, increaseamount)
        self.__VerticalChange = verticalchange
        self.__MaxHeight = maxheight
        self.__VerticalPosition = 0

    def IncreaseSpeed(self):
        self.__VerticalPosition += self.__VerticalChange
        if (self.__VerticalPosition > self.__MaxHeight):
            self.__VerticalPosition = self.__MaxHeight
        Vehicle.SetCurrentSpeed(self, Vehicle.GetCurrentSpeed(self) + Vehicle.GetIncreaseAmount(self))
        if (Vehicle.GetCurrentSpeed(self) > Vehicle.GetMaxSpeed(self)):
            Vehicle.SetCurrentSpeed(self, Vehicle.GetMaxSpeed(self));
        Vehicle.SetHorizontalPosition(self, Vehicle.GetHorizontalPosition(self) + Vehicle.GetCurrentSpeed(self))



# Question 3
Animal = ['' for x in range(20)]
Colour = ['' for y in range(10)]
global AnimalTopPointer
global ColourTopPointer
AnimalTopPointer = 0
ColourTopPointer = 0

def PushAnimal(DataToPush):
    global AnimalTopPointer
    if AnimalTopPointer == 20:
        return False
    else:
        Animal[AnimalTopPointer] = DataToPush
        AnimalTopPointer += 1
        return True

def PopAnimal():
    global AnimalTopPointer
    if AnimalTopPointer == 0:
        return ''
    else:
        ReturnData = Animal[AnimalTopPointer-1]
        AnimalTopPointer -= 1
        return ReturnData



def PushColour(DataToPush):
    global ColourTopPointer
    if ColourTopPointer == 20:
        return False
    else:
        Colour[ColourTopPointer] = DataToPush
        ColourTopPointer += 1
        return True


def PopColour():
    global ColourTopPointer
    if ColourTopPointer == 0:
        return ''
    else:
        ReturnData = Colour[ColourTopPointer-1]
        ColourTopPointer -= 1
        return ReturnData


def ReadData():
    try:
        file = open('ColourData.txt', 'r')
        gile = open('AnimalData.txt', 'r')
        for line in file:
            data = file.readline().strip()
            PushColour(data)
        for ligma in gile:
            datea = gile.readline().strip()
            PushAnimal(datea)
    except IOError:
        print("File not found")

def OutputItem():
    enimel = PopAnimal()
    coler = PopColour()
    if enimel != '' and coler != '':
        print(coler, " ", enimel)
    elif coler == '':
        print("No colour")
    elif enimel == '':
        print("No animal")

ReadData()
OutputItem()
OutputItem()
OutputItem()
OutputItem()
