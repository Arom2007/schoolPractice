List = [7, 42, 15, 93, 28, 64, 3, 51, 76, 19, 37, 88, 12, 55, 100]
# def BubbleSort(List):
#     for x in range(15):
#         for y in range(14):
#             if List[y] > List[y+1]:
#                 List[y], List[y+1] = List[y+1], List[y]
#
#
# BubbleSort(List)

def insertionSort(List):
    for x in range(15):
        currentvalue = List[x]
        index = x
        while x != 0 and List[x - 1] > currentvalue:
            List[x] = List[x-1]
            x -= 1
        List[x]= currentvalue



def BinarySearch(List, value, lb, ub):
    while lb <= ub:
        mid = (ub + lb) // 2
        if List[mid] == value:
            print("Value is found at ", mid, " index")
            return mid
        elif List[mid] > value:
            ub = mid - 1
        else:
            lb = mid + 1
    print("Value not found")
    return -1


my_list = [1, 3, 5, 7, 9]
BinarySearch(my_list, 9, 0, 4)