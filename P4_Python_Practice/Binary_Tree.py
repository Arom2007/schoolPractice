Tree = []


class Node:
    def __init__(self,left,data,right):
        self.left = left
        self.data = data
        self.right = right



def adddata(data):
    if Tree == []:
        Tree.append(Node(-1,data,-1))
    else:
        Pointer = 0
        Tree.append(Node(-1,data,-1))
        flag = False
        while flag == False:
            if data < Tree[Pointer].data:
                if Tree[Pointer].left == -1:
                    Tree[Pointer].left = len(Tree) -1
                    flag = True
                else:
                    Pointer = Tree[Pointer].left
            else:
                if Tree[Pointer].right == -1:
                    Tree[Pointer].right = len(Tree)-1
                    flag = True
                else:
                    Pointer = Tree[Pointer].right


adddata(11)
adddata(9)
adddata(10)
adddata(7)
adddata(6)
adddata(8)
adddata(5)
adddata(13)
adddata(12)


def Binarysearch(searchvalue, pointer):
    if searchvalue == Tree[pointer].data:
        return "found"
    elif searchvalue < Tree[pointer].data and Tree[pointer].left != -1:
        return Binarysearch(searchvalue,Tree[pointer].left)
    elif searchvalue > Tree[pointer].data and Tree[pointer].right != -1:
        return Binarysearch(searchvalue,Tree[pointer].right)
    else:
        return "not found"