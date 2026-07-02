def Unknown(x,y):
    if x<y:
        print(x+y)
        return Unknown(x+1,y)*2
    elif x == y:
        return 1
    else:
        print(x+y)
        return Unknown(x-1,y)//2
print(Unknown(10,15))
print("#######")
print(Unknown(10,10))
print("#######")
print(Unknown(15,10))
print("#######")

def IterativeUnknown(x,y):
    Total = 1
    while x!= y:
        print(x+y)
        if x<y:
            x += 1
            Total = Total * 2
        else:
            x -= 1
            Total = Total // 2
    return Total

print(IterativeUnknown(10,15))
print("#######")
print(IterativeUnknown(10,10))
print("#######")
print(IterativeUnknown(15,10))
print("#######")