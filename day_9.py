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