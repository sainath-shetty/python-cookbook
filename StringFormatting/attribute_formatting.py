class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
p1 = Person("Sainath",24)
# using attribute formatting 

sentence = "my name is {} and i am {} years old".format(p1.name, p1.age)
print(sentence)

sentence = "my name is {0} and i am {1} years old {0} is my name".format(p1.name, p1.age)
print(sentence)

sentence = "my name is {0.name} and i am {0.age} years old".format(p1)
print(sentence)