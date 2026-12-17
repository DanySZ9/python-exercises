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