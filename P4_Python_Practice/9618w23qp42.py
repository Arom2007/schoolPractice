def IterativeCalculate(Number):
    Total = 0
    ToFind = Number
    while Number != 0:
        if ToFind%Number == 0:
            Total = Total + Number
        Number = Number - 1
    return Total

def RecursiveCalculate(Number, ToFind):
    if Number == 0:
        return 0
    else:
        if ToFind % Number == 0:
            print(Number)
            return Number + RecursiveCalculate(Number-1,ToFind)
        else:
            return RecursiveCalculate(Number-1,ToFind)

a = RecursiveCalculate(10,10)
print("The recursive value is", a)