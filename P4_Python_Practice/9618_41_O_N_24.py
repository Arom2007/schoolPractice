# QUESTION NUMBER 3 LINKED LIST
LinkedList = []
for i in range(1, 20):
    LinkedList.append([-1, i])
LinkedList.append([-1, -1])
FirstEmpty = 0
FirstNode = -1

def InsertData():
    global LinkedList, FirstNode, FirstEmpty
    for x in range(1, 6):
        data = int(input("Enter a data you fatass: "))
        if FirstEmpty == -1:
            print("List is full, so cannot add.")
        else:
            LinkedList[FirstEmpty][0] = data
            temp = LinkedList[FirstEmpty][1]
            LinkedList[FirstEmpty][1] = FirstNode
            FirstNode = FirstEmpty
            FirstEmpty = temp

def OutputLinkedList():
    global LinkedList, FirstNode, FirstEmpty
    pointer = FirstNode
    while pointer != -1:
        outdata = LinkedList[pointer][0]
        pointer = LinkedList[pointer][1]
        print(outdata)

InsertData()
OutputLinkedList()

def RemoveData(data):
    global LinkedList
    global FirstNode
    global FirstEmpty

    if LinkedList[FirstNode][0] == data:
        temp = LinkedList[FirstNode][1]
        LinkedList[FirstNode][1] = FirstEmpty
        FirstEmpty = FirstNode
        FirstNode = temp

    else:
        if FirstNode != -1:
            temp = FirstNode
            previousptr = -1
            while data != LinkedList[temp][0] and temp != -1:
                previousptr = temp
                temp = LinkedList[temp][1]

            if LinkedList[temp][0] == data:
                LinkedList[previousptr][1]= LinkedList[temp][1]
                LinkedList[temp][0] = -1
                LinkedList[temp][1] = FirstEmpty
                FirstEmpty = temp

RemoveData(3)
print("After Removal: ")
OutputLinkedList()


