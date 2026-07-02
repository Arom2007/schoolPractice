# Example implementation of linked list using array of nodes (record UDT) and pointers
# Node type declaration using class (as python doesn't support record/structure type)

class node:
    def __init__(self, data, pointer):
        self.data = data
        self.pointer = pointer


def initialise(num):
    global myList, headPtr, freePtr, listMax
    listMax = int(num)
    myList = [node('*', i + 1) for i in range(listMax)]
    myList[listMax - 1].pointer = nullPtr
    headPtr = nullPtr
    freePtr = 0


def insert(dat):
    global myList, headPtr, freePtr
    if freePtr == nullPtr:
        print('Not inserted. No space in memory')
    else:
        newPtr = freePtr
        freePtr = myList[freePtr].pointer
        myList[newPtr].data = dat
        curPtr = headPtr
        while curPtr != nullPtr and dat > myList[curPtr].data:
            prevPtr = curPtr
            curPtr = myList[curPtr].pointer
        if curPtr == headPtr:
            headPtr = newPtr
        else:
            myList[prevPtr].pointer = newPtr
        myList[newPtr].pointer = curPtr
        print(f"'{dat} inserted successfully.")


def remove(dat):
    global myList, headPtr, freePtr
    if headPtr == nullPtr:
        print("Linked-list is empty")
    else:
        curPtr = headPtr
        while curPtr != nullPtr and dat != myList[curPtr].data:
            prevPtr = curPtr
            curPtr = myList[curPtr].pointer
        if curPtr == nullPtr:
            print(f"'{dat}' not found in linked-list.")
        else:
            if curPtr == headPtr:
                headPtr = myList[curPtr].pointer
            else:
                myList[prevPtr].pointer = myList[curPtr].pointer
            myList[curPtr].data = '*'
            myList[curPtr].pointer = freePtr
            freePtr = curPtr
            print(f"'{dat}' deleted successfully.")


def search(dat):
    global myList, headPtr
    if headPtr == nullPtr:
        print('Linked-list is empty')
    else:
        curPtr = headPtr
        while curPtr != nullPtr and dat != myList[curPtr].data:
            prevPtr = curPtr
            curPtr = myList[curPtr].pointer
        if curPtr == nullPtr:
            print(f"'{dat}' not found in linked-list.")
        else:
            print(f"'{dat}' found in linked-list.")


def showMyList():
    global myList, listHead
    curPtr = headPtr
    print("\nLIST : ", end='')
    while curPtr != nullPtr:
        print(myList[curPtr].data, end=' ')
        curPtr = myList[curPtr].pointer
    print()


def showAll():
    global myList, headPtr, freePtr, listMax
    print('=' * 30)
    for x in range(listMax):
        print(f"{x}. {myList[x].data} {myList[x].pointer}")
    print(f'==== HEAD:{headPtr} === FREE:{freePtr} ====')


def menu():
    print('\n===== LINKED LIST OPERATIONS =====')
    print('1. Insert\n2. Remove\n3. Search\n4. Quit')
    choice = int(input('\nEnter your choice (1-4): '))
    while not 1 <= choice <= 4:
        choice = int(input('Invalid choice. Enter again: '))
    return choice


listMax = headPtr = freePtr = myList = choice = 0
nullPtr = -1

# main program
initialise(input("How many items will the linked-list have?: "))
while True:
    choice = menu()
    if choice == 4:
        break
    elif choice == 1:
        insert(input("Enter data to insert: "))
    elif choice == 2:
        insert(input("Enter data to remove: "))
    elif choice == 3:
        search(input("Enter data to search: "))
    showMyList()
    showAll()