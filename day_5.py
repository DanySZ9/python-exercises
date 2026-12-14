# 1. Declare a empty list
# 2. Declare a list with more than 5 items
lst = []
gamertags = ["DaNYsZ99", "Criss", "Angeel", "Jazianiqulador", "PanesitoGamer"]

# 3. Find the lenght of your list
print(len(gamertags)) # 5

# 4. Get the first item, the middle item and the last item of the list
print(gamertags[0], gamertags[len(gamertags)//2], gamertags[-1])

# 5. Declare a list called mixed_data_types, put your(name, age, height, marital status, address)
# 6. Declare a list variable named it_companies and assign initial values Facebook, Google, Microsoft, Apple, IBM, Oracle and Amazon.
mixed_data_types = ['Daniel', 20, 1.65, "Single", "Mexico"]
it_companies = ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']

# 7. Print the list using print()
# 8. Print the number of companies in the list
# 9. Print the first, middle and last company
print(it_companies)
print(f"Number of Companies: {len(it_companies)}")
print(it_companies[0], it_companies[len(it_companies)//2],it_companies[-1])

# 10. Print the list after modifying one of the companies
it_companies[2] = "Samsung"
print(it_companies)

# 11. Add an IT company to it_companies
it_companies.append('NVIDIA')
print(it_companies)

# 12. Insert an IT company in the middle of the companies list
it_companies.insert(len(it_companies)//2, 'AMD')
print(it_companies)

# 13. Change one of the it_companies names to uppercase (IBM excluded!)
it_companies[2] = it_companies[2].upper()
print(it_companies)

# 14. Join the it_companies with a string '#;  '
print('#; '.join(it_companies))
print('; '.join(it_companies))

# 15. Check if a certain company exists in the it_companies list.
company = input('Enter a company: ')
companies = [com.lower() for com in it_companies]

if company.lower() in companies:
    company_id = companies.index(company.lower())
    company = it_companies[company_id]
    print(f'{company} is there')
else:
    print(f'{company} is not there')

# 16. Sort the list using sort() method
# 17. Reverse the list in descending order using reverse() method
it_companies.sort()
print(it_companies)
it_companies.sort(reverse=True)
print(it_companies)

# 18. Slice out the first 3 companies from the list
# 19. Slice out the last 3 companies from the list
# 20. Slice out the middle IT company or companies from the list
print(it_companies[0:3])
print(it_companies[-3::])

middle = len(it_companies)//2
if len(it_companies) % 2 == 0:
    print(it_companies[middle+1:middle-1])
else:
    print(it_companies[middle:middle+1])
    
# 21. Remove the first IT company from the list
# 22. Remove the middle IT company or companies from the list
# 23. Remove the last IT company from the list
# 24. Remove all IT companies from the list
it_companies.pop(0)
it_companies.pop(len(it_companies)//2)
it_companies.pop()
it_companies.clear()

# 25. Destroy the IT companies list
del it_companies

# 26. Join the following lists:
front = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back = ['Node','Express', 'MongoDB']
front.extend(back)

# 27. After joining the lists in question 26. Copy the joined list and assign it to a variable full_stack, then insert Python and SQL after Redux.
full_stack = front.copy()
print(full_stack)

full_stack.insert(full_stack.index('Redux') + 1, 'Python')
full_stack.insert(full_stack.index('Redux') + 2, 'SQL')
print(full_stack)

# LEVEL 2
# 1. The following is a list of 10 students ages:
ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]