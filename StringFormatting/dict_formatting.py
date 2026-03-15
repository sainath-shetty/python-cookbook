sentence = 'my name is {name} and i am {age} years old and i live in {city  }'.format(name='Sainath', age=25, city='Mumbai')

# dictionary 
person = {'name': 'Sainath', 'age': 25, 'city': 'Mumbai'}

sentence = 'my name is {} and i am {} years old and i live in {}'.format(person['name'],person['age'],person['city'])
print(sentence)


# if we have repeated use of value we can index it.

sentence = "my name is {0} and i am {1} years old and i live in {2}. {0} is a programmer".format(person['name'],person['age'],person['city'])
print(sentence)

tag='h1'
text='this is heading'
sentence = '<{0}>{1}</{0}>'.format(tag, text)
print(sentence)

sentence = 'my name is {name} and i am {age} years old and i live in {city}'.format(**person) # these is called unpacking the dictionary
print(sentence)

sentence = 'my name is {0[name]} and i am {0[age]} years old and i live in {0[city]}'.format(person)  # here 0 indicates the index of the argument passed to format, which is person dictionary
print(sentence)