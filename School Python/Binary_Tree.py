class node:
    def __init__(self, data, lPtr, rPtr):
        self.data = data
        self.lPtr = lPtr
        self.rPtr = rPtr

def initialise(num):
    global rootPtr, freePtr, treeMax, myTree
    treeMax = int(num)
    myTree = [node("*", i+1, -1) for i in range(treeMax)]
    myTree[-1].lPtr = -1
    rootPtr = -1
    freePtr = 0

    def insert(newData):
        global rootPtr, freePtr, treeMax, myTree
        if freePtr == -1:
            print(f"'{newData}' not inserted! No space in memory.")
        else:
            newPtr = freePtr
            freePtr = myTree[freePtr].lPtr
            myTree[newPtr].data = newData
            myTree[newPtr].lPtr = -1
            curPtr = rootPtr
            while curPtr != -1:
                prevPtr = curPtr
                if newData > myTree[curPtr].data:
                    curPtr = myTree[curPtr].rPtr
                    branch = "R"
                else:
                    curPtr = myTree[curPtr].lPtr
                    branch = "L"
            if rootPtr == -1:
                rootPtr = newPtr
            elif branch == "R":
                myTree[prevPtr].rPtr = newPtr
            else:
                myTree[prevPtr].lPtr = newPtr
            print(f"'{newData}' inserted successfully.")

def search(searchData):
    global rootPtr, treeMax, myTree
    if rootPtr == -1:
        print('The tree is empty.')
    else:
        curPtr = rootPtr
        while curPtr != -1 and searchData != myTree[curPtr].data:
            prevPtr = curPtr
            if searchData < myTree[curPtr].data:
                curPtr = myTree[curPtr].lPtr
            else:
                curPtr = myTree[curPtr].rPtr
            if curPtr == -1:
                print(f"'{searchData}' was not found in the tree.")
            else:
                print(f"'{searchData}' was found in the tree.")

def showAll():
    global rootPtr, freePtr, treeMax, myTree
    print("+-------+------+----------+------+")
    print("| INDEX | LPTR |   DATA   | RPTR |")
    print("+-------+------+----------+------+")
    # for x in range(treeMax)