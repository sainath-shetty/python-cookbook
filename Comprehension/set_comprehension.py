# set is also a list but with a unique values

nums = [1, 2, 3, 3, 4, 4, 1, 5, 6, 7]
my_set = set()
for n in nums:
    my_set.add(n)

print(my_set)

# set comprehension

my_set = {n for n in nums}
print(my_set)

# using map + lambda

my_set = set(map(lambda n: n, nums))
print(my_set)
