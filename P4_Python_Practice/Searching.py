# BINARY SEARCH
def binary_search(item_list, item):
    first = 0
    last = len(item_list)-1
    found = False
    while (first<=last and found == False):
        mid = (first + last)//2
        if item_list[mid] == item:
            found = True
        elif item < item_list[mid]:
            last = mid - 1
        elif item > item_list[mid]:
            first = mid + 1
    return found

print(binary_search([1,2,3,5,8], 8))


# SERIAL SEARCH
def serial_search(data_list, data):
    Found = False
    last = len(data_list) - 1
    count = 0
    while count<=last and not Found:
        if data_list[count] == data:
            Found = True
        else:
            count += 1
    return Found

print(serial_search([1,2,3,5,8], 6))