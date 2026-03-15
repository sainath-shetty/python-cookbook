for i in range(0,11):
    print(f"Number: {i:02}")  # :02 means to format the number with at least 2 digits, padding with zeros if necessary

for i in range(0,11):
    print("Number is {:02}".format(i))

pi=3.141592653589793
print(f"Pi is approximately {pi:.2f}")  # .2f means to format the number with 2 decimal places
print("Pi is approximately {:.2f}".format(pi))

# to format a number with commas as thousands separators
print(f"power of 10 is {10**6:,}")  # , means to use commas as thousands separators
print("power of 10 is {:,}".format(10**6))

# to format the number to comma separated value as well as roundoff to 2 digits
print(f"power of 10 is {10**6:,.2f}")
print("power of 10 is {:,.2f}".format(10**6))