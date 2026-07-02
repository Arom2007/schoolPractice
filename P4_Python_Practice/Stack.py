# STACK
# Stack Operations include PUSH (for writing data) and POP (for removing and outputting topmost data).
# There is also a peek function that lets user to see the topmost item without popping it.
# Stack is based on First in Last out principle.

def initialise_stack():
    global mystack, toppointer, basepointer, stacksize
    mystack = [None for index in range(stacksize)]
    basepointer = 0
    toppointer = -1


def push(item):
    global mystack, toppointer, basepointer, stacksize
    if toppointer < stacksize - 1:
        toppointer += 1
        mystack[toppointer] = item
    else:
        print("Stack is full, cannot push any more items.")


def pop():
    global mystack, toppointer, basepointer, stacksize
    if toppointer == -1:
        print("Stack is empty, there is nothing to pop.")
    else:
        item = mystack[toppointer]
        toppointer -= 1
        return item


def peek():
    global mystack, toppointer, basepointer, stacksize
    if toppointer == -1:
        print("Stack is empty, there is nothing to peek.")
    else:
        return mystack[toppointer]


def print_stack():
    global mystack, toppointer, basepointer, stacksize
    if toppointer == -1:
        print("Stack is empty, there is nothing to print.")
    else:
        print("Contents of the stack from top to bottom are as follows: ")
        for i in range(toppointer, -1, -1):
            print(mystack[i])


def menu():
    print("STACK OPERATIONS")
    print("1. Push \n2. Pop \n3.Peek \n4. Print \n5. Quit")
    choice = int(input("Enter your choice: "))
    while choice < 1 and choice > 5:
        print("Please choose valid choice.")
    return choice


# GLOBAL DECLARATIONS
mystack = []
stacksize = 0
basepointer = 0
toppointer = 0


# MAIN PROGRAM
stacksize = int(input("Enter stack size: "))
initialise_stack()
while True:
    choice = menu()
    if choice == 1:
        item = int(input("Enter data to push: "))
        push(item)
    elif choice == 2:
        print("Item popped: ", pop())
    elif choice == 3:
        print("Top item: ", peek())
    elif choice == 4:
        print_stack()
    else:
        break
