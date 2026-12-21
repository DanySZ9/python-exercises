# sets
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]

# LEVEL 1
# 1. Find the length of the set it_companies
amount_companies = len(it_companies)
print(f'Total Amount: {amount_companies}')

# 2. Add 'Twitter' to it_companies
it_companies.add('Twitter')

# 3. Insert multiple IT companies at once to the set it_companies
it = ('Steren', 'Instagram', 'NVIDIA', 'Logitech', 'Redragon')
it_companies.update(it)

# 4. Remove one of the companies from the set it_companies
print(f'Company deleted: {it_companies.pop()}')
print(it_companies)

# 5. What is the difference between remove and discard
# Remove method can show a error if the item doesn't exist so we need to do a system where we need confirm first if the item exist
# Discard method doesn't show error. This just show the result so we can use that without confirm if exist the item first.

# LEVEL 2
# 1. Join A and B
# Sets don't repeat values, each value is unique.
print(A.union(B))

# 2. Find A intersection B
print(A.intersection(B))
print(A & B)

# 3. Is A subset of B
print(A.issubset(B))

# 4. Are A and B disjoint sets
print(A.isdisjoint(B))

# 5. Join A with B and B with A
print(A.union(B))
print(B.union(A))

# 6. What is the symmetric difference between A and B
print(A.symmetric_difference(B)) # set()
print(B.symmetric_difference(A)) # {27, 28}

print(A.difference(B)) # set()
print(B.difference(A)) # {27, 28}

# 7. Delete the sets completely
del A
del B

# LEVEL 3
# 1. Convert the ages to a set and compare the length of the list and the set, which one is bigger?
print(f'List lenght: {len(list(age))}') # This is bigger than sets because shows repeat values. In a set values are uniques.
print(f'Set lenght: {len(set(age))}') 

# 2. Explain the difference between the following data types: string, list, tuple and set
# String is a value of caracters, where numbers are not numerical values. It's only a value.
# List, tuple and set are a way to keep various values in one variable. The diference is that:
# Sets only keep unique values.
# Tuples are not modificably
# And lists are normal lists. We can do changes, and keep a lot of type values.

# 3. I am a teacher and I love to inspire and teach people. How many unique words have been used in the sentence? Use the split methods and set to get the unique words.
sentence = 'I am a teacher and I love to inspire and teach people.'
print(sentence.split())

sentence = set('I am a teacher and I love to inspire and teach people.')
print(sentence)