# Question 1
class node:
    def __init__(self, Ddata, DnextNode):
        self.data = Ddata
        self.nextNode = DnextNode

LinkedList = [node(1, 1), node(5, 4), node(6, 7), node(7, -1), node(2, 2), node(0, 6),
              node(0, 8), node(56, 3), node(0, 9), node(0, -1)]

startPointer = 0
emptyList = 5

def outputNodes(linkedList, startpointer):
    currentPointer = startPointer
    while currentPointer != -1:
        print(str(LinkedList[currentPointer].data))
        currentPointer = LinkedList[currentPointer].nextNode


outputNodes(LinkedList, startPointer)


def addNode(LinkedList, startPointer, emptyList):
    if emptyList == -1:
        return False
    else:
        datatoadd = input("Enter data to add to the linked list you mother chigger: ")
        currentpointer = emptyList
        previouspointer = 0
        LinkedList[emptyList].data = datatoadd
        emptyList = LinkedList[emptyList].nextNode
        LinkedList[currentpointer].nextNode = -1
        ctr = startPointer
        dick = False
        while dick == False:
            previouspointer = ctr
            ctr = LinkedList[ctr].nextNode
            if ctr == -1:
                LinkedList[previouspointer].nextNode = currentpointer
                dick = True


addNode(LinkedList, startPointer, emptyList)
outputNodes(LinkedList, startPointer)


# Question 3
class TreasureChest:
    def __init__(self, thequestion, theanswer, thepoints):
        self.__question = thequestion
        self.__answer = theanswer
        self.__points = thepoints

def readData():
    try:
        file = open('TreasureChest.txt', 'r')
        arrayTreasure = []
        for x in range(5):
            kweston = file.readline().strip()
            ansir = file.readline().strip()
            poynts = file.readline().strip()
            arrayTreasure.append(TreasureChest(kweston, ansir, poynts))
        file.close()
    except IOError:
        print("No fucking file could be found mf.")