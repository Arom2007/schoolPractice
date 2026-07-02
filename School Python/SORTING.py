# # BUBBLE SORT
# list = [9, 7, 5, 3, 6, 1, 2, 0, 4, 8]
# def bubblesort():
#     # DECLARE X, Y, temp : INTEGER
#     for x in range(0, 10):
#         for y in range(0, 10-x-1):
#             if list[y] > list[y + 1]:
#                 temp = list[y]
#                 list[y] = list[y+1]
#                 list[y + 1] = temp
#
# bubblesort()
# print(list)

# INSERTION SORT
def insertionsort():
    #DECLARE pointer, temp, valuetosort : INTEGER
    for pointer in range(1, 10):
        print(pointer)
        valuetosort = list[pointer]
        temp = pointer
        while temp > 0 and valuetosort < list[temp-1]:
            list[temp] = list[temp-1]
            temp -= 1
        list[temp] = valuetosort


list = [9, 7, 5, 3, 6, 1, 2, 0, 4, 8]
insertionsort()
print(list)


