# Design an OOP solution to implement a stack.
# Include methods for constructor, push, pop and print.
class stack():
    def __init__(self, maxItems):
        self.__max = maxItems
        # self.__tos =
        self.__data = [None for i in range(maxItems)]


    def push(self, newItem):
        if self.__tos == self.__max - 1:
            return False
        else:
            self.__tos += 1
            self.__data[self.__tos] = newItem
            return True

    def pop(self):
        if self.__tos == -1:
            return "Empty"
        else:
            topItem = self.__data[self.__tos]
            self.__data[self.__tos]