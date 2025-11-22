#Yesterday we learned about variables and python built-in functions.
#Today we will learn about strings in Python

#Strings are sequences of characters enclosed in quotes.
#You can use single quotes (' '), double quotes (" "), or triple quotes (''' ''' or """ """) for strings.
#Here are some examples of strings:
letter = 'A'
word = "Hello"
sentence = """This is a sentence."""
paragraph = '''This is a paragraph.
It can span multiple lines.'''

#You can print strings using the print() function
print(letter)
print(word)
print(sentence)
print(paragraph)

#We can also concat strings using the + operator
first_name = 'Renz Bryan'
last_name = 'Paz'
full_name = first_name + ' ' + last_name
print(full_name)

#We can also use escape sequences in strings
new_line = 'Hello \nWorld'
print(new_line)
tab = 'Hello \tWorld'
print(tab)
backslash = 'Hello \\ World'
print(backslash)

#We can format strings
fname = 'Renz Bryan'
l_name = 'Paz'
flname = 'My name is {} {}'.format(fname, l_name)
print(flname)

#Let's try using it with numbers and basic arithmetic
a = 5
b = 10
print('{} + {} = {}'.format(a, b, a + b))
print('{} - {} = {}'.format(a, b, a - b))
print('{} * {} = {}'.format(a, b, a * b))
print('{} / {} = {}'.format(a, b, a / b))

#Let's try getting the area of a circle with string formatting
import math
radius = 30
print('The area of a circle with radius {} is {}'.format(radius, math.pi * radius ** 2))