# Write an example for different Python data types such as Number(Integer, Float, Complex), String, Boolean, List, Tuple, Set and Dictionary.

# Integer
first_number = 100
second_number = 43
result = first_number + second_number
print(result, ' = ', type(result)) # The result is a number integer = 57 = int

# Float
pi = 3.14
print(pi, ' = ', type(pi)) # 3.14  =  <class 'float'>

# Complex
complex_number = 4 - 4j
print(complex_number, ' = ', type(complex_number)) # (4-4j)  =  <class 'complex'>

# String
name = 'Daniel Omar'
last_name = 'Martinez Gutierrez'
print(name, last_name, ' = ', type(name)) # Daniel Omar Martinez Gutierrez  =  <class 'str'>

# Boolean
is_active = True
print(is_active, ' = ', type(is_active)) # True  =  <class 'bool'>

# List 
food = ['Arroz con leche', 'Tacos', 'Postre de limon', 'Queso', 'Postres', 'Helado', 'Flan', 'Pastel']
print(food)
print(type(food)) # <class 'list'>

# Tuple 
phrases = ('you can do it', 'we can learn everything', 'learning new things')
numbers = (1, 2, 3, 4, 5, 6, 7, 8, 9, 0)
print(phrases)
print(numbers)
print(type(phrases)) # <class 'tuple'>
print(type(numbers)) # <class 'tuple'>

# Set
years = {12, 20, 23, 9}
print(years, ' = ', type(years)) # {9, 12, 20, 23}  =  <class 'set'>

# Dictionary
people = {'Name': 'Roberto', 'Age': '22'}
print(people, ' = ', type(people)) # {'Name': 'Roberto', 'Age': '22'}  =  <class 'dict'>

# Find an Euclidean distance between (2, 3) and (10, 8)
x = [2, 10]
y = [3, 8]

e_fisrtPart = (x[1] - x[0]) ** 2
e_secondPart = (y[1] - y[0]) ** 2

import math
result = math.sqrt(e_fisrtPart + e_secondPart) # I used the import of 'math' to do the squart of the addition result of ecuations.

print('The Euclidean distance between the points is:', float(result)) # The Euclidean distance between the points is: 9.433981132056603