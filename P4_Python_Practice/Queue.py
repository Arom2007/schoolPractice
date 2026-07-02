# QUEUE
# Queue operations include ENQUEUE (adding items into the queue) and DEQUEUE (removing first item of the queue).
# QUEUE is based on First in First out principle.

def initalise_queue():
    global myqueue, queuesize, numitems, frontpointer, endpointer
    myqueue = [None for index in range(queuesize)]
    endpointer = -1
    frontpointer = -1
    numitems = 0


def enqueue(item):
    global myqueue, queuesize, numitems, frontpointer, endpointer
    if numitems == queuesize:
        print("Cannot enqueue, queue is full.")
    else:
        endpointer += 1
        if endpointer == queuesize:
            endpointer = 0
        myqueue[endpointer] = item
        if frontpointer == -1:
            frontpointer = 0
        numitems += 1


def dequeue():
    global myqueue, queuesize, numitems, frontpointer, endpointer
    if numitems == 0:
        print("Nothing to dequeue, queue is emtpy.")
    else:
        item = myqueue[frontpointer]
        frontpointer += 1
        if frontpointer == queuesize:
            frontpointer = 0
        numitems -= 1
        return item


def printqueue():
    global myqueue, queuesize, numitems, frontpointer, endpointer
    if numitems == 0:
        print("\nQueue is empty")
    else:
        print("\nContents of queue from front to end: ")
        index = frontpointer
        while True:
            if index == endpointer:
                break
            else:
                index += 1
                if index == queuesize: index = 0

    print()