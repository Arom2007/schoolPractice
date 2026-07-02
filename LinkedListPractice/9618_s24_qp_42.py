# Question 2
class Node:
    def __init__(self, data):
        self.__LeftPointer = -1
        self.__Data = data
        self.__RightPointer = -1

    def GetLeft(self):
        return self.__LeftPointer

    def GetData(self):
        return self.__Data

    def GetRight(self):
        return self.__RightPointer

    def SetLeft(self, left):
        self.__LeftPointerl = left

    def SetData(self, data):
        self.__Data = data

    def SetRight(self, right):
        self.__RightPointer = right

class TreeClass:
    def __init__(self):
        self.FirstNode = -1
        self.NumberNodes = 0
        self.Tree = [Node(-1) for x in range(20)]


    def InsertNode(self, NewNode):
        if self.NumberNodes == 0:
            self.Tree[self.NumberNodes].SetData(NewNode)
            self.NumberNodes += 1
            self.FirstNode = 0
        else:
            self.Tree[self.NumberNodes].SetData(NewNode)
            pointer = self.FirstNode
            flag = False
            if self.Tree[pointer].GetData() > NewNode:
                if self.Tree[pointer].GetLeft() == -1:
                    self.Tree[pointer].SetLeft(self.NumberNodes)
                    flag = True
                else:
                    pointer = self.Tree[pointer].GetLeft()
            else:
                if self.Tree[pointer].GetRight == -1:
                    self.Tree[pointer].SetRight(self.NumberNodes)
                    flag = True
                else:
                    pointer = self.Tree[pointer].GetRight()
            self.NumberNodes += 1
