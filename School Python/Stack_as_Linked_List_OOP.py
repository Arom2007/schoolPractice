class node:
    def __init__(self, data, ptr):
        self.__data = data  # private data : String
        self.__ptr = ptr  # private ptr : Integer
    def getData(self):
        return self.__data
    def getPtr(self):
        return self.__ptr
    def setData(self, data):
        self.__data = data
    def setPtr(self,ptr):
        self.__ptr = ptr

class stack:
    # private dataStack : Array[0:size] of Node
    # private ptr : Integer
    def __init__(self, size):
        self.__dataStack = [node("", -1) for i in range(size)]
        self.__tosPtr = -1
    def push(self, newData):
        if self.__tosPtr < len(self.__dataStack) - 1:
            self.__tosPtr = self.__tosPtr + 1
            self.__dataStack[self.__tosPtr] = newData
        else:
            return "Stack is full, cannot enter push new item."
    def pop(self):
        if self.__tosPtr == -1:
            return "Stack is empty, cannot pop any items."
        else:
            item = self.__dataStack[self.__tosPtr]
            self.__dataStack[self.__tosPtr].setData("")
            self.__dataStack[self.__tosPtr].setPtr(-1)
            self.__tosPtr = self.__tosPtr - 1
            return item

    def peek(self):
        if self.__tosPtr == -1:
            return "Stack is empty, nothing to peek at."
        else:
            return self.__dataStack[self.__tosPtr].getData()
    def printStack(self):
        pass

