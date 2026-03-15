import re

sentence = 'EDEN2-6666-Enhancement of the eden_documentation Enhancement. Ha HaHa'

pattern = re.compile(r'EDEN2-6666')  #returns a match object if the pattern is found in the sentence, otherwise it returns None

match = pattern.match(sentence)
print(match)
print(sentence[0:10]) # returns the first 10 characters of the sentence
print(match.group()) # returns the matched string

# special characters in regex
pattern = re.compile(r'\d') # \d is used to match any digit character
matches = pattern.finditer(sentence) # finditer() is used to find all occurrences of the pattern in the sentence and returns an iterator of match objects
for match in matches:
    print(match)
    print(match.group())

pattern = re.compile(r'.') # . is used to match any character except a newline character
matches = pattern.finditer(sentence)
for match in matches:
    print(match.group())

pattern = re.compile(r'\.') # \. is used to match a dot character, since . is a special character in regex that matches any character, we need to escape it with a backslash to match a literal dot character
matches = pattern.finditer(sentence)
for match in matches:
    print("Found a dot at position:", match.start()) # start() is used to get the starting position of the matched string in the sentence

# pattern.search() returns first occurence of the pattern in the sentence, while pattern.match() returns a match object only if the pattern is found at the beginning of the sentence
pattern = re.compile(r'Enhancement')
match = pattern.search(sentence)
print(match)

pattern = re.compile(r'\bHa') # \b is used to match a word boundary
matches = pattern.finditer(sentence)
for match in matches:
    print(match)

pattern = re.compile(r'\bHa\b') # \b is used to match a word boundary, so this pattern will only match the word "Ha" and not "HaHa"
matches = pattern.finditer(sentence)
for match in matches:
    print(match)\

pattern = re.compile(r'\BHa') # \B is used to match a non-word boundary, so this pattern will match "Ha" in "HaHa" but not the standalone "Ha"
matches = pattern.finditer(sentence)
for match in matches:
    print(match)

pattern = re.compile(r'^EDEN')
match = pattern.match(sentence) # since the pattern is at the beginning of the sentence, it will return a match object
print(match)

pattern =  re.compile(r'HaHa$')
match = pattern.search(sentence)
print(match)