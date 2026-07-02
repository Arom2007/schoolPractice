# Write a Python program to find those numbers which are divisible by 7 and multiples of 5, between 1500 and 2700 (both included).
for i in range(1500, 2700):
    if i % 7 == 0 and i % 5 == 0:
        print(i)


# Write a Python program to convert temperatures to and from Celsius and Fahrenheit.
# [ Formula : c/5 = f-32/9 [ where c = temperature in celsius and f = temperature in fahrenheit ]
choice = input("Do you want to enter data in celsius or fahrenheit (C/F)? ")
data = int(input("Enter data in your chosen unit: "))
valid = False
while valid == False:
    if choice.upper() == "C":
        fahrenheit = (data*9)/5 +32
        valid = True
        print(data,"°C in Fahrenheit is ", fahrenheit,"°F")
    elif choice.upper() == "F":
        celsius = ((data-32)/9)*5
        valid = True
        print(data,"°F in celsius is ", celsius,"°C")
    else:
        print("Please input appropriate unit.")
        valid = False


# Write a Python program to calculate the sum of a list of numbers using recursion.
def list_sum(numlist):
    sum = 0
    if len(numlist) == 1:
        print(numlist[0])
    else:
        for i in range(0, len(numlist)):
            sum = sum + numlist[i]
    return sum


print(list_sum([2, 4, 5, 6, 7]))



# Write a Python program to calculate the sum of the digits of a non-negative number.
num_ber = (input("Enter a number: "))
numsum = 0
for x in range(0,len(num_ber)):
    numsum = numsum + int(num_ber[x])
print("Sum of digits = ",numsum)