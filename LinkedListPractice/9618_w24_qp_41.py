# Question 3
global LinkedList
LinkedList= []
for x in range(19):
    LinkedList.append([x, -1, x+1])
LinkedList.append([20, -1, -1])
print(LinkedList)
global FirstEmpty
FirstEmpty = 0
global FirstNode
FirstNode = -1


def InsertData():
    global LinkedList, FirstEmpty, FirstNode
    for i in range(5):
        datatoadd = int(input("Enter Data to be Added: "))
        if FirstEmpty == -1:
            print("Linked List is full, cannot add data.")
        else:
            LinkedList[FirstEmpty][1] = datatoadd
            FirstNode = FirstEmpty
            FirstEmpty = LinkedList[FirstEmpty][2]
