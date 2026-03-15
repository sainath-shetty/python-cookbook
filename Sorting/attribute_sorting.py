class Employee:
    def __init__(self, name, age,salary):
        self.name = name
        self.age = age
        self.salary = salary

    def __repr__(self):
        return '({},{},${})'.format(self.name,self.age,self.salary)

e1 = Employee("John", 30, 50000)
e2 = Employee("Alice", 25, 60000)
e3 = Employee("Bob", 35, 55000)

employees = [e1, e2, e3]
# sort by name custom function
def get_name(emp):
    return emp.name
# here key take the lambda function that takes an employee object and returns the name attribute, which is used for sorting
sorted_by_name = sorted(employees, key=get_name)
print("Employees sorted by name:", sorted_by_name) 

# shortcut use lambda function instead of custom function
sorted_by_salary = sorted(employees, key=lambda emp:emp.salary)
print("Employees sorted by salary:", sorted_by_salary)


## on more way is to use the attrgetter from operator module
from operator import attrgetter
sorted_by_age = sorted(employees, key=attrgetter('age'))
print("Employees sorted by age:", sorted_by_age)
