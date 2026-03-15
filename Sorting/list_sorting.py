l = [9,6,5,3,2,4,4,1,2]

s_li=sorted(l)  # returns a new sorted list, leaving the original list unchanged

print(f"Sorted list: {s_li}")
print(f"Original list: {l}")

l.sort()
print(f"Sorted list: {l}")  # sort() modifies the original list in place and returns None

# Descending order sorted list

rs_li = sorted(l,reverse=True)
print(f"Descending sorted list: {rs_li}")

print(f"Original list: {l}")
l.sort(reverse=True)
print(f"Descending sorted list: {l}")

#normal sorting with negative values 

l = [9,6,5,3,2,4,4,1,2,-1,-5]
s_li=sorted(l)
print(f"Sorted list: {s_li}")
l.sort()
print(f"Sorted list: {l}")

# sorting with absolute values

s_li=sorted(l,key=abs)
print(f"Sorted list by absolute values: {s_li}")
l.sort(key=abs)
print(f"Sorted list by absolute values: {l}")

# sorting with absolute values in descending order

s_li=sorted(l,key=abs,reverse=True)
print(f"Descending sorted list by absolute values: {s_li}")