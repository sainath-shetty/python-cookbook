# File objects

f = open("test.txt", "r")  # Open a file for reading
print(f.name)
print(f.mode)

f.close()  # Close the file

# using context manager to automatically close the file
with open("FileObjects/test.txt", "r") as f:
    print(f.name)
    file_contents = f.read()
    print(file_contents)
    print(f.mode)
print(f.closed)
print(f.mode)
# print(f.read())   # ValueError: I/O operation on closed file. The file is already closed, so we cannot perform any operations on it.

# get the contents line by line 

with open("FileObjects/test.txt", "r") as f:
    file_contents = f.readline()
    print(file_contents,end="") # end="" is used to avoid adding an extra newline character after each line, since readline() already includes the newline character at the end of each line.
    file_contents = f.readline()
    print(file_contents)

with open("FileObjects/test.txt", "r") as f:
    for line in f:
        print(line,end='')

print('\n')

# printing specified characters
with open("FileObjects/test.txt","r") as f:

    f_contents= f.read(30)
    print(f_contents,end="")

    f_contents = f.read(30)
    print(f_contents,end='')
    
    f_contents = f.read(30)
    print(f_contents,end='')

    f_contents = f.read(30)
    print(f_contents,end='')

print("Using loops")
with open ("FileObjects/test.txt","r") as f:
    size_to_read = len(f.read())
    print(size_to_read)

with open("FileObjects/test.txt","r") as f:
    size_to_read = len(f.read())
    print(size_to_read)
    f.seek(0)  # move the file pointer to the beginning of the file
    print(f.tell())  # returns the current position of the file pointer
    while size_to_read > 0:
        print(f.read(30),end="")
        size_to_read -= 30
print('\n')
print("Again looping")
with open("FileObjects/test.txt","r") as f:
    size_to_read = 10
    file_contents=f.read(size_to_read)
    while(len(file_contents)>0):
        print(file_contents,end="*")
        file_contents=f.read(size_to_read)
    print('\n')
    print(f.tell())

# Experimenting with f.seek()

with open("FileObjects/test.txt","r") as f:
    print(f.read(10))
    print(f.tell()) # f.tell() is used to get the current position of the file pointer in the file. It returns the position in bytes from the beginning of the file. In this case, after reading 10 characters, the file pointer is at the 10th byte of the file.
    f.seek(20)   # fseek() is used to move the file pointer to a specified position in the file. 
    # The position is specified in bytes from the beginning of the file. In this case, we are moving the file pointer to the 10th byte of the file.
    print(f.read(10))

with open("FileObjects/test2.txt",'w') as f:
    f.write("This is a test file. This file is used to demonstrate file handling in Python.")
    f.write("by sainath shetty ")


with open("FileObjects/test2.txt",'r') as f:
    print(f.read())

with open("FileObjects/test2.txt",'a') as f:
    f.write(" This line is added using append mode.")
    f.write("this is appended")

with open("FileObjects/test2.txt",'r') as f:
    print(f.read())


with open("FileObjects/test2.txt",'w') as f:
    f.write("Test")
    f.seek(0)
    f.write("B")
with open("FileObjects/test2.txt",'r') as f:
    print(f.read())


