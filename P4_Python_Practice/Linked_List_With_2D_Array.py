def initialise(num):
    global myList, headPtr, freePtr, listMax
    listMax = int(num)
    myList = [['*', i + 1] for i in range(listMax)]
    myList[listMax - 1][1] = nullPtr
    headPtr = nullPtr
    freePtr = 0


def insert(dat):
    global myList, headPtr, freePtr
    if freePtr == nullPtr:
        print('Not inserted. No space in memory')
    else:
        newPtr = freePtr
        freePtr = myList[freePtr][1]
        myList[newPtr][0] = dat
        curPtr = headPtr
        prevPtr = nullPtr
        while curPtr != nullPtr and dat > myList[curPtr][0]:
            prevPtr = curPtr
            curPtr = myList[curPtr][1]
        if curPtr == headPtr:
            headPtr = newPtr
        else:
            myList[prevPtr][1] = newPtr
        myList[newPtr][1] = curPtr
        print(f"'{dat}' inserted successfully.")


def remove(dat):
    global myList, headPtr, freePtr
    if headPtr == nullPtr:
        print("Linked-list is empty")
    else:
        curPtr = headPtr
        prevPtr = nullPtr
        while curPtr != nullPtr and dat != myList[curPtr][0]:
            prevPtr = curPtr
            curPtr = myList[curPtr][1]
        if curPtr == nullPtr:
            print(f"'{dat}' not found in linked-list.")
        else:
            if curPtr == headPtr:
                headPtr = myList[curPtr][1]
            else:
                myList[prevPtr][1] = myList[curPtr][1]
            myList[curPtr][0] = '*'
            myList[curPtr][1] = freePtr
            freePtr = curPtr
            print(f"'{dat}' deleted successfully.")


def search(dat):
    global myList, headPtr
    if headPtr == nullPtr:
        print('Linked-list is empty')
    else:
        curPtr = headPtr
        while curPtr != nullPtr and dat != myList[curPtr][0]:
            curPtr = myList[curPtr][1]
        if curPtr == nullPtr:
            print(f"'{dat}' not found in linked-list.")
        else:
            print(f"'{dat}' found in linked-list.")


def showMyList():
    global myList, headPtr
    curPtr = headPtr
    print("\nLIST : ", end='')
    while curPtr != nullPtr:
        print(myList[curPtr][0], end=' ')
        curPtr = myList[curPtr][1]
    print()


def showAll():
    global myList, headPtr, freePtr, listMax
    print('=' * 30)
    for x in range(listMax):
        print(f"{x}. {myList[x][0]} {myList[x][1]}")
    print(f'==== HEAD:{headPtr} === FREE:{freePtr} ====')


def menu():
    print('\n===== LINKED LIST OPERATIONS =====')
    print('1. Insert\n2. Remove\n3. Search\n4. Quit')
    choice = int(input('\nEnter your choice (1-4): '))
    while not 1 <= choice <= 4:
        choice = int(input('Invalid choice. Enter again: '))
    return choice


listMax = headPtr = freePtr = choice = 0
nullPtr = -1

# Main program
initialise(input("How many items will the linked-list have?: "))
while True:
    choice = menu()
    if choice == 4:
        break
    elif choice == 1:
        insert(input("Enter data to insert: "))
    elif choice == 2:
        remove(input("Enter data to remove: "))
    elif choice == 3:
        search(input("Enter data to search: "))
    showMyList()
    showAll()