# 1. Create an empty tuple
tpl = ()
print(type(tpl))

# 2. Create a tuple containing names of your sisters and your brothers (imaginary siblings are fine)
# 3. Join brothers and sisters tuples and assign it to siblings
# 4. How many siblings do you have?
brothers = ('Julian', 'Juan')
sisters = ('Michelle', 'Jacky')
family = (brothers + sisters)
print(f'Listado de hermano(a)s: {family}')
print(f'Cantidad: {len(family)}')

# 5. Modify the siblings tuple and add the name of your father and mother and assign it to family_members
family_members = family + ('Gabina', 'Cuca', 'Laura', 'Chelly')
print(family_members)

# LEVEL 2
# 1. Unpack siblings and parents from family_members
sibling1, sibling2, sibling3, sibling4, *parents = family_members
print(sibling1)
print(sibling2)
print(sibling3)
print(sibling4)
print(parents)

# 2. Create fruits, vegetables and animal products tuples. Join the three tuples and assign it to a variable called food_stuff_tp.
fruits = ('Apple', 'Banana', 'Orange', 'Grape', 'Strawberry', 'Watermelon', 'Pineapple', 'Mango', 'Peach', 'Cherry', 'Pear', 'Kiwi', 'Lemon', 'Coconut', 'Blueberry')
vegetables = ('Carrot', 'Potato', 'Tomato', 'Onion', 'Brocoli', 'Cucumber', 'Lettuce', 'Spinach', 'Cabbage', 'Corn', 'Pepper', 'Garlic', 'Pumpkin', 'Celery', 'Cauliflower')
animal = ('Chicken', 'Beef', 'Pork', 'Fish', 'Shrimp', 'Turkey', 'Lamb', 'Bacon', 'Sausage', 'Ham', 'Milk', 'Cheese', 'Butter', 'Eggs', 'Yogurt')

food_stuff_tp = fruits + vegetables + animal
print(len(food_stuff_tp))

# 3. Change the about food_stuff_tp tuple to a food_stuff_lt list
food_stuff_lt = list(food_stuff_tp)
print(f'Ahora es una lista de tipo: {type(food_stuff_lt)}')

# 4. Slice out the middle item or items from the food_stuff_tp tuple or food_stuff_lt list.
print('We can\'t remove a item in a tuple because tuples are not modifiable.')
print(f'Amount Items in List: {len(food_stuff_lt)}')
print(f'Item or items that will be remove is: {food_stuff_lt[len(food_stuff_lt) // 2]}')
food_stuff_lt.pop(len(food_stuff_lt) // 2)
print(f'Amount Items in List: {len(food_stuff_lt)}')

# 5. Slice out the first three items and the last three items from food_stuff_lt list
print(f'This first three items of list will be delete: {food_stuff_lt[:3]}')
print(f'This last three items of list will be delete: {food_stuff_lt[-3:]}')
print(f'Amount before delete items: {len(food_stuff_lt)}')

del food_stuff_lt[-3:]
del food_stuff_lt[:3]

print(f'Amount after delete items: {len(food_stuff_lt)}')

# Delete the food_stuff_tp tuple completely
del food_stuff_tp

# Check if an item exists in tuple:
nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')

print('Estonia' in nordic_countries)
print('Iceland' in nordic_countries)