import datetime

# Get the current date and time
now = datetime.datetime.now()
print("Current date and time:", now)

sentence = "Todays date : {:%B %d, %Y}".format(now)
print(sentence)

sentence = "Time now : {:%I:%M %p}".format(now)
print(sentence)

sentence = "{0:%B %d, %Y } falls on {0:%A} day of the week and it is {0:%j}th day of the year {0:%Y}".format(now)
print(sentence)