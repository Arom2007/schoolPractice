# 9618/42/M/J/21

# Question 1 (a)
class node:
    def __init__(self, data, nextNode):
        self.data = data # INTEGER
        self.nextNode = nextNode # INTEGER



# Question 1 (b)
# DECLARE linkedList[0:9] : ARRAY OF node
linkedList = []
linkedList.append(node(1, 1))
linkedList.append(node(5, 4))
linkedList.append(node(6, 7))
linkedList.append(node(7, -1))
linkedList.append(node(2, 2))
linkedList.append(node(0, 6))
linkedList.append(node(0, 8))
linkedList.append(node(56, 3))
linkedList.append(node(0, 9))
linkedList.append(node(0, -1))
startPointer = 0
emptyList = 5
# Question 1 (c) (i)
def outputNodes(linkedList, startPointer):
    # DECLARE startPointer : INTEGER
    # DECLARE nextNode : INTEGER
    currentPointer = startPointer
    while currentPointer != -1:
        print(linkedList[currentPointer].data)
        currentPointer = linkedList[currentPointer].nextNode

outputNodes(linkedList, startPointer)