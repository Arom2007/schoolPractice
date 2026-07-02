# # Question 1 (a)
# def ReadData():
#     # DECLARE colorlist : ARRAY[1:45] OF STRING
#     colorlist = []
#     try:
#         file = open('Data.txt')
#         colorlist = file.read().split("\n")
#         file.close()
#         return colorlist
#     except:
#         print("No file found.")
#
#
# # Question 1 (b) (i)
# def FormatArray(xlist):
#     concat = ""
#     for i in range(0, len(xlist)):
#         concat = concat + " " + xlist[i]
#     return concat
#
#
# # Question 1 (b) (ii)
# # Main Program
# list2beformatted = ReadData()
# print(FormatArray(list2beformatted))
#
#
# # Question 1 (c)
# def CompareStrings(string1, string2):
#     for x in range(0, len(string1)):
#         if string1[x] == string2[x]:
#             pass
#         elif string1[x] > string2[x]:
#             return 2
#         elif string2[x] > string1[x]:
#             return 1
#
#
# # # Question 1 (d) (i)
# def Bubble(stringarray):
#     for index in range(0, len(stringarray)-1):
#         result = CompareStrings(stringarray[index], stringarray[index + 1])
#         print(result)
#         if result == 2:
#             temp = stringarray[index + 1]
#             stringarray[index + 1] = stringarray[index]
#             stringarray[index] = temp
#     return (stringarray)
#
# # Question 1 (d) (ii)
# stringray = ["l", "d", "aha", "ef", "h", "z"]
# sortedlist = Bubble(stringray)
# doublesortedlist = Bubble(stringray)
# print(doublesortedlist)
# print(FormatArray(doublesortedlist))
#
#
# # Question 2 (a) (i)
# class Horse():
#     def __init__(self, HName, HMaxFenceHeight, HPercentageSuccess):
#         self.__Name = HName
#         self.__MaxFenceHeight = HMaxFenceHeight
#         self.__PercentageSuccess = HPercentageSuccess
#
# # Question 2 (a) (ii)
#     def GetName(self):
#         return self.__Name
#
#     def GetMaxFenceHeight(self):
#         return self.__MaxFenceHeight
#
#     def Success(self, Height, Risk):
#         if Height > self.__MaxFenceHeight:
#             return self.__PercentageSuccess * 0.2
#         else:
#             if Risk == 1:
#                 return self.__PercentageSuccess
#             elif Risk == 2:
#                 return self.__PercentageSuccess * 0.9
#             elif Risk == 3:
#                 return self.__PercentageSuccess * 0.8
#             elif Risk == 4:
#                 return self.__PercentageSuccess * 0.7
#             else:
#                 return self.__PercentageSuccess * 0.6
#
#
#
#             # Question 2 (b) (i)
# Horses = []
# Horses.append(Horse("Beauty", 150, 72))
# Horses.append(Horse("Jet", 160, 65))
# print(Horses[0].GetName())
# print(Horses[1].GetName())
#
#
# # Question 2 (c) (i)
# class Fence():
#     def __init__(self, FHeight, FRisk):
#         self.__Height = FHeight
#         self.__Risk = FRisk
#
#     def GetHeight(self):
#         return self.__Height
#
#     def GetRisk(self):
#         return self.__Risk
#
#
# # Question 2 (c) (ii)
# Course = []
# count = 0
# while count < 4:
#     fheight = int(input("Enter valid fence height: "))
#     frisk = int(input("Enter valid fence risk: "))
#     if fheight >= 70 and fheight <= 180 and frisk >=1 and frisk <= 5:
#         Course.append(Fence(fheight, frisk))
#         count += 1


# Question 2 (d)
# Starts from line 72


# Question 3 (a)
LinkedList = [[-1, i+1] for i in range(0, 20)]
LinkedList[19][1] = -1
FirstNode = -1
FirstEmpty = 0

print(LinkedList)


# Question 3 (b)
def InsertData():
    global LinkedList, FirstNode, FirstEmpty
    if FirstNode == -1:
        FirstNode = 0
        CurrentNode = FirstNode
    else:
        CurrentNode = FirstEmpty
    for i in range(0, 5):
        if FirstEmpty != -1:
            NextEmpty = LinkedList[FirstEmpty][1]
            LinkedList[FirstEmpty][0] = int(input("Enter a value: "))
            FirstEmpty = NextEmpty
    print(LinkedList)

def OutputLinkedList():
    global LinkedList, FirstNode, FirstEmpty

    CurrentPointer = FirstNode
    Flag = False
    while Flag == False:
        if LinkedList[CurrentPointer][0] != -1:
            print(LinkedList[CurrentPointer][0])
            CurrentPointer = LinkedList[CurrentPointer][1]
            Flag = False
        else:
            Flag = True
InsertData()
OutputLinkedList()

def RemoveData(valuetoremove):
    global LinkedList, FirstNode, FirstEmpty
    if LinkedList[FirstNode] == valuetoremove:
       NewFirstNode = LinkedList[FirstNode][1]
       FirstEmpty = FirstNode
       FirstNode = NewFirstNode
    else:
        if FirstNode != -1:
            CurrentPointer = FirstNode
            prevpointer = -1
            while LinkedList[CurrentPointer][0] != valuetoremove and CurrentPointer != -1:
                prevpointer = CurrentPointer
                CurrentPointer = LinkedList[CurrentPointer][1]
            if LinkedList[CurrentPointer][0] == valuetoremove:
                LinkedList[prevpointer][1] = LinkedList[CurrentPointer][1]
                LinkedList[CurrentPointer][0] = -1
                LinkedList[CurrentPointer][1] = FirstEmpty
                FirstEmpty = CurrentPointer

