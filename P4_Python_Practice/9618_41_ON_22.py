# Question 3 (a)
ArrayNodes = [[-1, -1, -1] for i in range(0,20)]
print(ArrayNodes)


# Question 3 (b)
ArrayNodes = [[1,20,5],[2,15,-1],[-1,3,3],[-1,9,4],[-1,10,-1],[-1,58,-1]]
FreeNodes = 6
RootPointer = 0

# Question 3 (c)
def SearchValue(Root, ValueToFind):
    if Root == -1:
        return -1
    else:
        if ArrayNodes[Root][1] == ValueToFind:
            return Root
