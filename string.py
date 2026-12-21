single_quote_string = 'Hello'
Dubble_quote_string = "Hello"
triple_quote_string = '''Hello'''

# multiline string in python
multiple_string = '''
this is 1st line string
this is 2nd line string
this is 3rd line string
'''
print(multiple_string)

# access charecter in string
char = "sridevi magadum"
print((single_quote_string[:]+" " +char[-7:])*3)

# string length checking using len() function
print(len(char))

# checking substring 
# a string which is part of main string smaller part of main string
print("sridevi" in char)

# string methods / methods
uchar = char.upper()
lchar = char.lower()

print(char)
print(lchar)

# string formatting - f string
name = "Aditya"
print(f"My name is {name.upper()}, I am enjoyin it")