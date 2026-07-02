#  9618/41/M/J/21
# Question number 2

arrayData = [10, 5, 6, 7, 1, 12, 13, 15, 21, 8]
def linearSearch(data):
    for i in range(10):
        if arrayData[i] == data:
            print("Data found")
            return True
    print("Data not found")
    return False

# datatofind = int(input("Enter value to find: "))
datatofind = 10
linearSearch(datatofind)

theArray = [1, 3, 4, 5, 9, 8]
def bubbleSort():
    for x in range(len(theArray)):
        for y in range(len(theArray)-1):
            if theArray[y] < theArray[y+1]:
                temp = theArray[y]
                theArray[y] = theArray[y+1]
                theArray[y+1] = temp


bubbleSort()
print(theArray)

# 9618/41/O/N/22
# Question 1

DataArray = [0 for i in range(100)]
def ReadFile():
    try:
        file = open("IntegerData.txt", 'r')
        for x in range(100):
            DataArray[x] = file.readline().strip("\n")
            DataArray[x] = int(DataArray[x])
    except IOError:
        print("Could not find file")



def FindValues():
    # valuetobefound = int(input("Enter a value between 1 and 100: "))
    valuetobefound = 69
    count = 0
    if valuetobefound < 1 or valuetobefound > 100:
        return print("Enter value within range.")
    else:
        for a in range(len(DataArray)):
            if DataArray[a] == valuetobefound:
                count += 1
        if count == 1:
            print(valuetobefound, "appears in the array", count, "time.")
        else:
            print(valuetobefound, "appears in the array", count, "times.")


ReadFile()
FindValues()


# 9618/42/O/N/22
# Question 1

rows = 100
cols = 2
Jobs = [[0] * cols] * rows
print(Jobs)

def Initialise():
    global Jobs, NumberOfJobs
    for i in range(100):
        Jobs[i][0] = -1
        Jobs[i][1] = 0
    NumberOfJobs = 0
    print(Jobs)

def AddJob(jobnumber, jobpriority):
    global Jobs, NumberOfJobs
    if NumberOfJobs == 100:
        print("Not Added")
    else:
        Jobs[NumberOfJobs] = [jobnumber, jobpriority]
        NumberOfJobs += 1
        print("Added")

Initialise()
AddJob(12, 10)
AddJob(526, 9)
AddJob(33, 8)
AddJob(12, 9)
AddJob(78, 1)
print(Jobs)


def InsertionSort():
    global Jobs, NumberofJobs
    for index in range(1, len(Jobs)):
        currentnumber = Jobs[index][0]
        currentpriority = Jobs[index][1]
        position = index
        while position > 0 and Jobs[position-1][1] > currentpriority:
            Jobs[position][0] = Jobs[position-1][0]
            Jobs[position][1] = Jobs[position-1][1]
            position -= 1
        Jobs[position][0] = currentnumber
        Jobs[position][1] = currentpriority
InsertionSort()
print(Jobs)


# 9618/41/M/J/23

File = open('Data1.txt', 'r')
dataarray = [['0'] for x in range(25)]
print(dataarray)
for i in range(25):
    dataarray[i] = File.readline().strip("\n")

print(dataarray)

    