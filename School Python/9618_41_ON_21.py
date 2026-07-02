# Question (3)
# (a)
# DECLARE ArrayNode : ARRAY[0:19, 0:3] OF INTEGER
ArrayNodes = [[0 for X in range(3)] for Y in range(20)]
# DECLARE RootNode : INTEGER
RootPointer = -1
# DECLARE FreeNode : INTEGER
FreeNode = 0


# (b)
def AddNode(ArrayNodes, RootPointer, FreeNode):
    NodeData = int(input("Enter the Data"))
    if FreeNode <= 19:
        ArrayNodes[FreeNode][0] = -1
        ArrayNodes[FreeNode][1] = NodeData
        ArrayNodes[FreeNode][2] = -1
        if RootPointer == -1: # Add to start
            RootPointer = 0
        else:
            Placed = False
            CurrentNode = RootPointer
            while Placed == False:
                if NodeData < ArrayNodes[CurrentNode][1]:
                    if ArrayNodes[CurrentNode][0] == -1:
                        ArrayNodes[CurrentNode][0] = FreeNode
                        Placed = True
                    else:
                        CurrentNode = ArrayNodes[CurrentNode][0]
                else:
                    if ArrayNodes[CurrentNode][2] == -1:
                        ArrayNodes[CurrentNode][2] = FreeNode
                        Placed = True
                    else:
                        CurrentNode = ArrayNodes[CurrentNode][2]
        FreeNode = FreeNode + 1
    else:
        print("Tree is full")
    return ArrayNodes, RootPointer, FreeNode