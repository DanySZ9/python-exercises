# 1. Create an empty dictionary called dog
dog = {}

# 2. Add name, color, breed, legs, age to the dog dictionary
dog['name'] = 'Muñeco'
dog['color'] = 'Brown, White'
dog['legs'] = 'Small'
dog['age'] = 4

print(dog) # {'name': 'Muñeco', 'color': 'Brown, White', 'legs': 'Small', 'age': 4}

# 3. Create a student dictionary and add first_name, last_name, gender, age, marital status, skills, country, city and address as keys for the dictionary
student = {'first_name':'Daniel', 'last_name':'Martinez', 'gender':'Masculine', 'age':20, 'marital_status':'Single', 'skills':['Python', 'Java', 'HTML/CSS', 'TailwindCSS', 'React/Angular'], 'country':'Mexico', 'city':'Nuevo Leon', 'address':112}

# 4. Get the length of the student dictionary
length = len(student)
print(length) # 9

# 5. Get the value of skills and check the data type, it should be a list
skills = student.get('skills')
print(f'Data type of Skills: {type(skills)}') # Data type of Skills: <class 'list'>

# 6. Modify the skills values by adding one or two skills
student['skills'].append('Blender')
student['skills'].append('CapCut')
print(student) # {'first_name': 'Daniel', 'last_name': 'Martinez', 'gender': 'Masculine', 'age': 20, 'marital_status': 'Single', 'skills': ['Python', 'Java', 'HTML/CSS', 'TailwindCSS', 'React/Angular', 'Blender', 'CapCut'], 'country': 'Mexico', 'city': 'Nuevo Leon', 'address': 112}

# 7. Get the dictionary keys as a list
k = student.keys()
print(f'Keys: {k}') # Keys: dict_keys(['first_name', 'last_name', 'gender', 'age', 'marital_status', 'skills', 'country', 'city', 'address'])

# 8. Get the dictionary values as a list
v = student.values()
print(f'Values: {v}') # Values: dict_values(['Daniel', 'Martinez', 'Masculine', 20, 'Single', ['Python', 'Java', 'HTML/CSS', 'TailwindCSS', 'React/Angular', 'Blender', 'CapCut'], 'Mexico', 'Nuevo Leon', 112])

# 9. Change the dictionary to a list of tuples using items() method
items = student.items()
print(items) # dict_items([('first_name', 'Daniel'), ('last_name', 'Martinez'), ('gender', 'Masculine'), ('age', 20), ('marital_status', 'Single'), ('skills', ['Python', 'Java', 'HTML/CSS', 'TailwindCSS', 'React/Angular', 'Blender', 'CapCut']), ('country', 'Mexico'), ('city', 'Nuevo Leon'), ('address', 112)])

# 10. Delete one of the items in the dictionary
student.popitem() # Delete the last item

# 11. Delete one of the dictionaries
del student