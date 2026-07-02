class staff:
    def __init__(self, staffID, title, fName, lName, salary):
        self.__staffID = staffID
        self.__title = title
        self.__fName = fName
        self.__lName = lName
        self.__salary = salary

    def show(self):
        print(f"ID: {self.__staffID}")
        print(f"Name: {self.__title} {self.__fName} {self.__lName}")
        print(f"Salary: {self.__salary}")


class teacher(staff):
    def __int__(self, staffID, title, fName, lName, salary, cRoom, fGroup):
        super().__init__(staffID, title, fName, lName, salary)
        self.__cRoom = cRoom
        self.__fGroup = fGroup

    def show(self):
        super().show()
        print(f"Classroom: {self.__cRoom}")
        print(f"Form Group: {self.__fGroup}")


class supportstaff(staff):
    def __init__(self, staffID, title, fName, lName, salary, FullOrPart, AcadDepartment):
        super().__init__(staffID, title, fName, lName, salary)
        self.__FullOrPart = FullOrPart
        self.__AcadDepartment = AcadDepartment

    def show(self):
        super().show()
        print(f"Part time or Full time: {self.__FullOrPart}")
        print(f"Academic Department: {self.__AcadDepartment}")
        


#