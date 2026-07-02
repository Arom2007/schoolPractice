class node:
    # private data : integer
    # private leftPointer : integer
    # private rightPointer : integer
    def __init__(self, data):
        self.__data = data
        self.__leftPointer = -1
        self.__rightPointer = -1
    # get methods
    def getLeft(self):
        return self.__leftPointer
    def getRight(self):
        return self.__rightPointer
    def getData(self):
        return self.__data
    # set methods
    def setLeft(self, ptr):
        self.__leftPointer = ptr
    def setRight(self, ptr):
        self.__rightPointer = ptr
    def setData(self, data):
        self.__data = data

class treeClass:
    # private tree:Array[0:9]: Of node
    # private firstNode : integer
    #private numberNodes : integer
    def __init__(self):
        self.__firstNode = -1
        self.__numberNodes = 0
        self.__tree = [node(-1) for i in range(10)]

    def insertNode(self, newNode):
        if self.__firstNode == -1:
            self.__tree[self.__numberNodes] = newNode
            self.__firstNode = 0
        else:
            self.__tree[self.__numberNodes] = newNode
            currentNode = self.__firstNode
            while currentNode != -1 and newNode.getData() > self.__tree[currentNode].getData():
                parentNode = currentNode

