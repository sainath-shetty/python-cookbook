import re 

sentence = ''' 321-555-4321 321.555.4321 '''

pattern = re.compile(r'\d{3}-\d{3}-\d{4}') # \d is used to match any digit character, {3} is used to match exactly 3 occurrences of the preceding character, - is used to match a literal dash character
match = pattern.search(sentence)
print(match)

pattern = re.compile(r'\d{3}\.\d{3}\.\d{4}') # \. is used to match a literal dot character, since . is a special character in regex that matches any character, we need to escape it with a backslash to match a literal dot character
match = pattern.search(sentence)
print(match)

# matching a file contents

with open('RegularExpression/wildcards','r') as f:
    file_contents = f.read()
    pattern = re.compile(r'Matches')
    matches = pattern.finditer(file_contents)
    for match in matches:
        print(match)

# optional matching 

pattern = re.compile(r'\d{3}[-.]\d{3}[-.]\d{4}')
matches = pattern.finditer(sentence)
for match in matches:
    print(match)

sentence += '321--555-4321'

pattern = re.compile(r'\d{3}[-.]+\d{3}[-.]+\d{4}') # + is used to match 1 or more occurrences of the preceding character, so this pattern will match both 321-555-4321 and 321--555-4321
matches = pattern.finditer(sentence)
for match in matches:
    print(match)

ticket='EDEN2-6464 -migrate the docs'
pattern = re.compile(r'[A-Z]+\d*-\d+')
JIRA_TICKET_PATTERN = re.compile(r"[A-Z][A-Z0-9]*-[0-9]+")
match = pattern.search(ticket)
match_curr_ticket= JIRA_TICKET_PATTERN.search(ticket)
print(match_curr_ticket.group())
print(match.group())


names = ''' Mr. Sainath 
           Ms. Satvi
           Mrs Harini
           Mr Nagesh'''
pattern = re.compile(r'M(r|s|rs)\.?\s[A-Za-z]+')
matches = pattern.finditer(names)
for match in matches:
    print(match)