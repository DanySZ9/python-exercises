# LEVEL 1
# 1. Get user input using input(“Enter your age: ”). If user is 18 or older, give feedback: You are old enough to drive. If below 18 give feedback to wait for the missing amount of years.
age = int(input("Enter your age: "))
soa = 18 - age

if age >= 18:
    print("You are old enough to learn to drive.")
else:
    print(f"You need {soa} more years to learn to drive.")

# 2. Compare the values of my_age and your_age using if … else. Who is older (me or you)? Use input(“Enter your age: ”) to get the age as input. You can use a nested condition to print 'year' for 1 year difference in age, 'years' for bigger differences, and a custom text if my_age = your_age.
my_age = int(input("Enter your age: "))
your_age = 30

if my_age > your_age:
    soa = my_age - your_age
    print(f"I\'m {soa} years older than you.")
else:
    soa = your_age - my_age
    print(f"You are {soa} years older than me.")

# 3. Get two numbers from the user using input prompt. If a is greater than b return a is greater than b, if a is less b return a is smaller than b, else a is equal to b. 
f_number = int(input("Enter number one: "))
s_number = int(input("Enter number two: "))

if f_number > s_number:
    print(f"{f_number} is greater than {s_number}")
elif s_number > f_number: 
    print(f"{f_number} is smaller than {s_number}")
elif s_number == f_number:
    print(f"{f_number} is equal to {s_number}")
else:
    print("ERROR")

# LEVEL 2
# 1. Write a code which gives grade to students according to theirs scores:
score = int(input("Enter your score: "))

if score <= 100 and score >= 90:
    print("A")
elif score <= 89 and score >= 80:
    print("B")
elif score <= 79 and score >= 70:
    print("C")
elif score <= 69 and score >= 60:
    print("D")
else:
    print("F")

# 2. Get the month from user input then check if the season is Autumn, Winter, Spring or Summer. If the user input is: September, October or November, the season is Autumn. December, January or February, the season is Winter. March, April or May, the season is Spring June, July or August, the season is Summer
autumn = ["September", "October", "November"]
winter = ["December", "January", "February"]
spring = ["March", "April", "May"]
summer = ["July", "August"]

month = str(input("Enter a month of the year: "))

if month in autumn:
    print("Autumn")
elif month in winter:
    print("Winter")
elif month in spring:
    print("Spring")
elif month in summer:
    print("Summer")
else:
    print("ERROR")

# 3. The following list contains some fruits:
# If a fruit doesn't exist in the list add the fruit to the list and print the modified list. If the fruit exists print('That fruit already exist in the list')
fruits = ['banana', 'orange', 'mango', 'lemon']
fruit = str(input("Enter a fruit: "))

if fruit.lower() in fruits:
    print("That fruit already exist in the list")
else:
    fruits.append(fruit.lower())
    print(f"Fruit added: {fruit.lower()}")
    print(fruits)

# LEVEL 3
# Here we have a person dictionary. Feel free to modify it!
person={
    'first_name': 'Daniel',
    'last_name': 'Martinez',
    'age': 20,
    'country': 'Mexico',
    'is_married': False,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
}

# Check if the person dictionary has skills key, if so print out the middle skill in the skills list.
if "skills" in person: 
    print("{} {} have {} skill.".format(person['first_name'], person['last_name'], person['skills'][len(person['skills'])//2]))
else: 
    print("{} {} don\'t have skills.".format(person['first_name'], person['last_name']))

# Check if the person dictionary has skills key, if so check if the person has 'Python' skill and print out the result.
if "skills" in person:
    if "Python" in person['skills']:
        print("{} {} have Python skill.".format(person['first_name'], person['last_name']))
    else:
        print("{} {} don\'t have Python skill.".format(person['first_name'], person['last_name']))
else:
    print("{} {} don\'t have skills.".format(person['first_name'], person['last_name']))

# If a person skills has only JavaScript and React, print('He is a front end developer'), if the person skills has Node, Python, MongoDB, print('He is a backend developer'), if the person skills has React, Node and MongoDB, Print('He is a fullstack developer'), else print('unknown title') - for more accurate results more conditions can be nested!
if "JavaScript" and "React" in person['skills']:
    print('He is a front end developer.')
elif "Node" and "Python" and "MongoDB" in person['skills']:
    print('He is a backend developer.')
elif "Node" and "React" and "MongoDB" in person['skills']:
    print('He is a fullstack developer.')
else:
    print('Unknown title.')

# If the person is married and if he lives in Finland, print the information in the following format:
if person['is_married'] == True and person['address']['street'] == "Finlandia":
    print("{} {} lives in {}. He is married.".format(person['first_name'], person['last_name'], person['address']['street']))
else:
    print("{} {} lives in {}. He is not married.".format(person['first_name'], person['last_name'], person['address']['street']))