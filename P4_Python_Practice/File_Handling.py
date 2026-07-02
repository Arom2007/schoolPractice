# FILE HANDLING
# In python there are four different methods of opening a file:
# 1) "r" - Read
# 2) "a" - Append
# 3) "w" - Write
# 4) "x" - Create

# In addition we can specify if the file should be handled as binary or text mode
# 1) "t" - Text mode
# 2) "b" - Binary mode


# Example of opening a file for read
# f = open("demofile.txt")  specifying the name of the file is enough for opening the file for read
# Or we can write the same line of code as
# f = open("demofile.txt), "rt") which means opening the file for reading text

# In order to read a file and print its content we can do
# f = open("demofile.txt, "rt")
# print(f.read())


#f = open("demofile.txt", "r")
# print(f.read(5))
# This prints the first 5 characters of the file.

# We can loop reading a file
# f = open("demofile.txt", "r")
# for x in f:
#   print(x)
# f.close  and dont forget to close the file


# Example of opening a file for append and then reading
# f = open("demofile2.txt", "a")
# f.write("Now the file has more content!")
# f.close()
#
# Open and read the file after the appending:
# f = open("demofile2.txt", "r")
# print(f.read())

# Example of opening a file for write and then reading
# f = open("demofile3.txt", "w")
# f.write("Woops! I have deleted the content!")
# f.close()
#
# Open and read the file after the overwriting:
# f = open("demofile3.txt", "r")
# print(f.read())


# Creating a new file
# f = open("myfile.txt", "x")