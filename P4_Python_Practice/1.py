class Node:
    def __init__(self,Vdata,VnextNode):
        self.data = Vdata
        self.nextNode = VnextNode

startPointer = 0
emptyList = 5
LinkedList = [Node(1,1),Node(5,4),Node(6,7),Node(7,-1),Node(2,2),Node(0,6),Node(0,8),Node(56,3),Node(0,9),Node(0,-1)]

def outputNodes(LinkedList,startPointer):
    while startPointer != -1:
        print(LinkedList[startPointer].data)
        startPointer = LinkedList[startPointer].nextNode

outputNodes(LinkedList,startPointer)

def addNodes(LinkedList,startPointer,emptyList):
    data = int(input("Enter a value: "))
    if emptyList < 0 or emptyList>9:
        return False
    else:
        newNode = Node(data, -1)
        temp = LinkedList[emptyList].nextNode
        LinkedList[emptyList] = newNode

        previouspointer = 0
        while startPointer != -1:
            previouspointer = startPointer
            startPointer = LinkedList[startPointer].nextNode
        LinkedList[previouspointer].nextyNode = emptyList

        emptyList = temp
        return True, emptyList


ReturnValue, emptyList = addNodes(LinkedList,startPointer,emptyList)
if ReturnValue == False:
    print("Value was not added")
else:
    print("Value was added")

print("#######")
outputNodes(LinkedList,startPointer)


