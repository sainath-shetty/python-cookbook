t = (1,2,7,6,5,4,3);

# sort() function doesnot work well with tuples because tuplese are immutable
# t.sort()  # AttributeError: 'tuple' object has no attribute 'sort'
sorted_t = sorted(t)

print(f"Sorted Tuple {sorted_t}")
