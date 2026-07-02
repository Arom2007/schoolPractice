# Question Number 2

# (a) (i)
class Vehicle:
    def __init__(self, vID, Mspeed, Iamount):
        # PRIVATE ID : STRING
        self.__ID = vID
        # PRIVATE MaxSpeed : INTEGER
        self.__MaxSpeed = Mspeed
        # PRIVATE CurrentSpeed : INTEGER
        self.__CurrentSpeed = 0
        # PRIVATE IncreaseAmount : INTEGER
        self.__IncreaseAmount = Iamount
        # PRIVATE HorizontalPosition : INTEGER
        self.__HorizontalPosition = 0


# (a) (ii)
    def GetCurrentSpeed(self):
        return self.__CurrentSpeed

    def GetIncreaseAmount(self):
        return self.__IncreaseAmount

    def GetHorizontalPosition(self):
        return self.__HorizontalPosition

    def GetMaxSpeed(self):
        return self.__MaxSpeed

# (a) (iii)
    def SetCurrentSpeed(self, setCspeed):
        self.__CurrentSpeed = setCspeed

    def SetHorizontalPosition(self, setHpos):
        self.__HorizontalPosition = setHpos

# (a) (iv)
    def IncreaseSpeed(self):
        self.__CurrentSpeed = self.__CurrentSpeed + self.__IncreaseAmount
        if self.__CurrentSpeed > self.__MaxSpeed:
            self.__CurrentSpeed = self.__MaxSpeed
        self.__HorizontalPosition = self.__HorizontalPosition + self.__CurrentSpeed

# (b) (i)
class Helicopter(Vehicle):
    def __init__(self, vID, Mspeed, Iamount, Vchange, Mheight):
        super().__init__(vID, Mspeed, Iamount)
        # PRIVATE VerticalChange : INTEGER
        self.__VerticalChange = Vchange
        # PRIVATE MaxHeight : INTEGER
        self.__MaxHeight = Mheight
        # PRIVATE VerticalPosition : INTEGER
        self.__VerticalPosition = 0