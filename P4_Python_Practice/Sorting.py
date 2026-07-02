# BUBBLE SORT
def bubble_sort(numlist):
    sorted = False
    last = len(numlist) -1
    count = 0
    for i in range(last):
        for count in range(0, last):
            if numlist[count] > numlist[count + 1]:
                temp = numlist[count]
                numlist[count] = numlist[count + 1]
                numlist[count + 1] = temp
            else:
                sorted = True


nlist = [14,46,43,27,57,41,45,21,70]
bubble_sort(nlist)
print(nlist)


# INSERTION SORT
def insertion_sort(nlist):
   for index in range(1, len(nlist)):

     currentvalue = nlist[index]
     position = index

     while position > 0 and nlist[position - 1] > currentvalue:
         nlist[position] = nlist[position - 1]
         position = position - 1

     nlist[position] = currentvalue

nlist = [14,46,43,27,57,41,45,21,70]
insertion_sort(nlist)
print(nlist)



    