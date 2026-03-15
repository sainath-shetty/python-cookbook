names=['sainath','venki','adithya']
companies=['google','amazon','microsoft']
print(list(zip(names,companies)))  # zip combines the two lists into a list of tuples, where each tuple contains one element from each list at the same index. The resulting list will have the same number of tuples as the length of the shorter input list. In this case, it will create a list of tuples pairing each name with its corresponding company.

my_dict={}

for name,company in zip(names,companies):
    my_dict[name] = company
print(my_dict)

# dictionary comprehension 

my_dict = {name:company for name,company in zip(names,companies)}
print(my_dict)

# in case we want to excllude some name then we can use if condition in the dictionary comprehension

my_dict = {name : company for name, company in zip(names,companies) if name!='adithya'}
print(my_dict)