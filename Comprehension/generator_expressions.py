# List expressions ([x for x in y]) create and store
#  entire lists in memory immediately, making them faster for small
#  datasets but memory-intensive. Generator expressions ((x for x in y))
#  use lazy evaluation to yield items one at a time, significantly reducing
# memory usage for large or infinite datasets


def gen_func(nums):
    for n in nums:
        yield n * n


nums = [1, 2, 3, 4, 5]
my_gen = list(gen_func(nums))
print(my_gen)

# generator expression
my_gen = (n * n for n in nums)


print(list(my_gen))
