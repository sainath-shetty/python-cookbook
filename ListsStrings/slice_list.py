my_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

print(my_list[-1])
print(my_list[-2])
print(my_list[-10])
print(my_list[0:5])
print(my_list[1:-2])
print(my_list[1:])

# step

print(my_list[1:-1:2])
print(my_list[-1:0:-2])
print(my_list[-1:0:1])  # returns empty list because the step is positive and the start index is greater than the stop index
print(my_list[::-1])  # returns the list in reverse order because the step is negative and the start and stop indices are not specified, so it defaults to the entire list.

print("sainath")