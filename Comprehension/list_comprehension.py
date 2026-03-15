nums = [1, 2, 3, 4, 5, 6, 7]
my_list = []

# list comprehension using for loop
for n in nums:
    my_list.append(n * 2)
print(my_list)

# short cut
my_list = [n * 2 for n in nums]
print(my_list)

# using map+lambda
# lambda n: n * 2 — an anonymous function that takes n and returns n * 2
# map(func, iterable) — applies the function to every element of nums, returning a map object (lazy iterator)
# list(...) — converts the map object to a list
my_list = list(map(lambda n: n * n, nums))
print(my_list)

my_list = []

for n in nums:
    if n % 2 == 0:
        my_list.append(n)
print(my_list)

# using filter + lambda
# lambda n: n % 2 == 0 — anonymous function that returns True if n is even, False if odd
# filter(func, iterable) — passes each element of nums through the lambda; only keeps elements where the result is True
# list(...) — converts the filter object (lazy iterator) into a list
my_list = list(filter(lambda n: n % 2 == 0, nums))
print(my_list)

# print only the vowels of in the string

text = " i am sainath shetty a programmer"

vowel_txt = list(filter(lambda c: c.lower() in "aeiou", text))
print(vowel_txt)

# remove the vowels of the string

consonant_txt = list(filter(lambda c: c.lower() not in "aeiou", text))
sentence = "".join(consonant_txt)
print(sentence)

# print the (letter,name)

my_list = []

for letter in "sainath":
    for num in range(4):
        my_list.append((letter, num))
print(my_list)

# short cut

my_list = [(letter, num) for letter in "abcd" for num in range(3)]
print(my_list)
