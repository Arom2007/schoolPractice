# Question 3 (a) (i)
class Node:
    def __init__(self, DData):
        self.__Data = DData
        self.__LeftPointer = -1
        self.__RightPointer = -1
# Question 3 (a) (ii)
    def GetLeft(self):
        return self.__LeftPointer

    def GetRight(self):
        return self.__RightPointer

    def GetData(self):
        return self.__Data

# Question 3 (a) (iii)
    def SetLeft(self, Lptr):
        self.__LeftPointer = Lptr

    def SetRight(self, Rptr):
        self.__RightPointer = Rptr

    def SetData(self, setData):
        self.__Data = setData


# Question 3 (b) (i)
class TreeClass:
    def __init__(self):
        self.Tree = [Node(-1) for x in range(0, 20)]
        self.FirstNode = -1
        self.NumberNodes = 0


# Question 3 (b) (ii)
    def InsertNode(self, NewNode):
        if self.FirstNode == -1:
            self.Tree[self.NumberNodes].SetData(NewNode)
            self.FirstNode = 0
            self.NumberNodes += 1
        else:
            self.Tree[self.NumberNodes].SetData(NewNode)
            pointer = self.FirstNode
            Flag = False
            while not Flag:
                if self.Tree[pointer].GetData() > NewNode:
                    if self.Tree[pointer].GetLeft() == -1:
                        self.Tree[pointer].SetLeft(self.NumberNodes)
                        Flag = True
                    else:
                        pointer = self.Tree[pointer].GetLeft()
                else:
                    if self.Tree[pointer].GetRight() == -1:
                        self.Tree[pointer].SetRight(self.NumberNodes)
                        Flag = True
                    else:
                        pointer = self.Tree[pointer].GetRight()
            self.NumberNodes += 1


    # Question 3 (b) (iii)
    def OutputTree(self):
        print("LeftPointer    Data    RightPointer")
        for i in range(self.NumberNodes):
            print(self.Tree[i].GetLeft(), "        ", self.Tree[i].GetData(), "        ", self.Tree[i].GetRight())

TheTree = TreeClass()
TheTree.InsertNode(10)
TheTree.InsertNode(11)
TheTree.InsertNode(5)
TheTree.InsertNode(1)
TheTree.InsertNode(20)
TheTree.InsertNode(7)
TheTree.InsertNode(15)

TheTree.OutputTree()




x= 1
y= 2

x,y = y,x

