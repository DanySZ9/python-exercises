# Day 2: 30 Days of python programming

first_name = 'Daniel Omar'
last_name = 'Martinez Gutierrez'
full_name = first_name + ' ' + last_name
country = 'Mexico'
city = 'Nuevo Leon'
age = 20
year = 2006
is_married = False
is_true = True
is_light_on = False
friend_firstname, friend_lastname, friend_age, friend_is_married = 'Angel', 'Sena', 21, False

print(type(first_name)) # str
print(type(last_name)) # str
print(type(full_name)) # str
print(type(country)) # str
print(type(city)) # str
print(type(age)) # int
print(type(year)) # int
print(type(is_married)) # bool
print(type(is_true)) # bool
print(type(is_light_on)) # bool
print(type(friend_firstname)) # str
print(type(friend_lastname)) # str
print(type(friend_age)) # int
print(type(friend_is_married)) # bool

print(len(first_name)) # 11
print('First Name:', len(first_name), 'Last Name:', len(last_name))
print('Difference:', len(first_name) - len(last_name)) # Result of rest of the lenght of my name and last name

num_one = 5
num_two = 4
total = num_one + num_two
diff = num_two - num_one
product = num_two * num_one
division = num_one / num_two
remainder = num_one % num_two
exp = num_one ** num_two
floor_division = num_one // num_two

radius_circle = 30
area_of_circle = 3.14 * (radius_circle ** 2)
circum_of_circle = 2 * 3.14 * radius_circle

print('Radius Circle:', radius_circle)
print('Area of Circle:', area_of_circle)
print('Circumference of Circle:', circum_of_circle)

radius_circle = int(input('Insert the radius circle: '))
area_of_circle = 3.14 * (radius_circle ** 2)
circum_of_circle = 2 * 3.14 * radius_circle

print('Radius Circle:', radius_circle)
print('Area of Circle:', area_of_circle)
print('Circumference of Circle:', circum_of_circle)

first_name, last_name, country, age = str(input('Add your first name: ')), str(input('Add your last name: ')), str(input('Add your country: ')), int(input('Add your age: '))

print(first_name)
print(last_name)
print(country)
print(age)