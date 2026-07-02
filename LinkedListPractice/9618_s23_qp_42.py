# Question 2
class SaleData:
    def __init__(self, id, quantity):
        self.ID = id
        self.Quantity = quantity


global CircularQueue
global Head, Tail
global NumberOfItems
CircularQueue = [SaleData('', -1), SaleData('', -1), SaleData('', -1), SaleData('', -1), SaleData('', -1)]
Head = 0
Tail = 0
NumberOfItems = 0


def Enqueue(newrecord):
    global CircularQueue
    global Head, Tail
    global NumberOfItems
    if NumberOfItems == 5:
        return -1
    else:
        if Tail == 0:
            CircularQueue[Tail] = newrecord
            NumberOfItems += 1
        elif Tail != 0:
            Tail += 1
            CircularQueue[Tail] = newrecord
            NumberOfItems += 1
        elif Tail == 5:
            Tail = Head
            CircularQueue[Tail] = newrecord
        return 1

def Dequeue():
    global CircularQueue
    global Head, Tail
    global NumberOfItems
    if NumberOfItems == 0:
        return -1
    else:
        RecordRemoved = CircularQueue[Head]
        NumberOfItems -= 1
        if Head == 4:
            Head = 0
        else:
            Head += 1
    return RecordRemoved
