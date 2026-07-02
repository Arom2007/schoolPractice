LinkedList = []
FirstNode = -1
FirstEmpty = 0
for i in range(1,19):
    LinkedList.append([-1,i])
LinkedList.append([-1,-1])

def InsertData():
    global  LinkedList
    global FirstNode
    global FirstEmpty
    for i in range(5):
        if FirstEmpty != -1:
            data = int(input("Enter a value: "))
            temp = LinkedList[FirstEmpty][1]
            LinkedList[FirstEmpty][0] = data
            LinkedList[FirstEmpty][1] = FirstNode
            FirstNode = FirstEmpty
            FirstEmpty = temp

def OutputLinkedList():
    global LinkedList
    global FirstNode
    global FirstEmpty
    temp = FirstNode
    while temp != -1:
        print(LinkedList[temp][0])
        temp = LinkedList[temp][1]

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



RemoveData(10)
print("After Removal: ")
OutputLinkedList()















