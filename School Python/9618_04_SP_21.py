TheData = [20, 3, 4, 8, 12, 99, 4, 26, 4]

# def InsertionSort(TheData):
#     count = 0
#     DataToInsert = 0
#     FirstElement = 0
#     LastElement = len(TheData)
#     for count in TheData:
#         inserted = 0
#         NextValue = count - 1


from random import randint

# The function randomizes all the numbers in between startnum and endnum.
def randomizer(startnum, endnum):
    mylist = [i for i in range(startnum, endnum+1)]
    print(mylist)
    for x in range(endnum-startnum+1):
        r = randint(0, len(mylist)-1)
        mylist[x], mylist[r] = mylist[r], mylist[x]
    return mylist


mylist = randomizer(32, 54)
print(mylist)
