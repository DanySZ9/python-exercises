space = " "

# 1. Concatenate the string 'Thirty', 'Days', 'Of', 'Python' to a single string, 'Thirty Days Of Python'. #
word1 = 'Thirty' + space + 'Days' + space + 'Of' + space + 'Python.'
print(word1)

# 2. Concatenate the string 'Coding', 'For' , 'All' to a single string, 'Coding For All'. # 
word2 = 'Coding' + space + 'For' + space + 'All.'
print(word2)

# 3. Declare a variable named company and assign it to an initial value "Coding For All". #
# 4. Print the variable company using print(). #
# 5. Print the length of the company string using len() method and print(). #
# 6. Change all the characters to uppercase letters using upper() method. #
# 7. Change all the characters to lowercase letters using lower() method. #
# 8. Use capitalize(), title(), swapcase() methods to format the value of the string Coding For All. #
company = "Coding For All"
print(company)
print(len(company)) # 15
print(company.upper()) # CODING FOR ALL.
print(company.lower()) # coding for all.

print(company.capitalize()) # Coding for all.
print(company.title()) # Coding For All.
print(company.swapcase()) # cODING fOR aLL.

# 9. Cut(slice) out the first word of Coding For All string. #
print(company[7:])

# 10. Check if Coding For All string contains a word Coding using the method index, find or other methods. #
print(company.index('Coding')) # 0
print(company.find('Coding')) # 0
print(company.rfind('Coding')) # 0
print(company.format('Coding')) # Coding For All.
print(company.isalpha()) # False
print(company.startswith('Coding')) # True <-

# 11. Replace the word coding in the string 'Coding For All' to Python. #
print(company.replace('Coding', 'Python'))

# 12. Change "Python for Everyone" to "Python for All" using the replace method or other methods. #
new = "Python for Everyone"
print(new.replace('Everyone', 'All'))

# 13. Split the string 'Coding For All' using space as the separator (split()) . #
print(company.split(" "))

# 14. "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon" split the string at the comma. # 
empresas = "Facebook, Google, Microsoft, Apple, IBM, Orable, Amazon"
print(empresas.split(', '))

# 15. What is the character at index 0 in the string Coding For All. #
print(company[0]) # C

# 16. What is the last index of the string Coding For All.
print(company[-1]) # l

# 17. What character is at index 10 in "Coding For All" string. #
print(company[10]) # space between 'for' and 'all'

# 18. Create an acronym or an abbreviation for the name 'Python For Everyone'. #
word = 'Python For Everyone'
print(word, '=', end=" ")
for i in range(len(word)):
    letter = word[i]
    if letter.isupper():
        print(letter, end='')

# Prevent to get the string ending up together
print()

# 19. Create an acronym or an abbreviation for the name 'Coding For All'.  
word = "Coding For All"
print(word, '=', end=" ")
for i in range(len(word)):
    letter = word[i]
    if letter.isupper():
        print(letter, end='')

# Prevent to get the string ending up together
print()

# 20. Use index to determine the position of the first occurrence of C in Coding For All.
# 21. Use index to determine the position of the first occurrence of F in Coding For All.
# 22. Use rfind to determine the position of the last occurrence of l in Coding For All People.
print('The position of the first ocurrence of C is', word.index('C'))
print('The position of the first ocurrence of F is', word.index('F'))
print('The position of the last ocurrence of l is', word.rfind('l'))

# 23. Use index or find to find the position of the first occurrence of the word 'because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
# 24. Use rindex to find the position of the last occurrence of the word because in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
# 25 and 27. Slice out the phrase 'because because because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
# 26. Find the position of the first occurrence of the word 'because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
sentence = 'You cannot end a sentence with because because because is a conjunction'
print(sentence.find('because'))
print(sentence.index('b'))
print(sentence.rindex('because'))
print(sentence[sentence.find('because'): sentence.find(' is a conjunction')])
print(sentence.find('because'))

""" Just to confirm the index of the first occurrence of the word 'because'
for i in range(len(sentence)):
    letter = sentence[i]
    print(i, '|', letter)
"""
# 28. Does 'Coding For All' start with a substring Coding?
if 'Coding For All'.startswith('Coding'):
    print('Yeah. The sentence start with \"Coding\"')
else:
    print('No. The sentence not start with \"Coding\"')

# 29. Does 'Coding For All' end with a substring coding?
if 'Coding For All'.endswith('coding'):
    print('Yeah. The sentence ends with \"coding\"')
else:
    print('No. The sentence doesn\'t end with \"coding\"')

# 30. '   Coding For All      '  , remove the left and right trailing spaces in the given string.
string = '   Coding For All      '
print(string.strip(space))

# 31. Which one of the following variables return True when we use the method isidentifier():
variable1 = "30DaysOfPython"
variable2 = "thirty_days_of_python"

print(variable1.isidentifier()) # False
print(variable2.isidentifier()) # True

# 32. The following list contains the names of some of python libraries: ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']. Join the list with a hash with space string.
libraries = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
print(' '.join(libraries))
print(', '.join(libraries))

# 33. Use the new line escape sequence to separate the following sentences.
sentence = "I am enjoying this challenge.\nI just wonder what is next."
print("================")
print(sentence)
print("================")

# 34. Use a tab escape sequence to write the following lines.
data = {"Name": "Daniel", "Age": 20, "Country": "Mexico", "City": "Apodaca"}
print(type(data))

print('Name\tAge\tCountry\tCity')
print('Daniel\t20\tMexico\tApodaca')
print("{}\t{}\t{}\t{}".format(
    data['Name'], 
    data['Age'], 
    data['Country'], 
    data['City']
))

# 35. Use the string formatting method to display the following:
radius = 10
area = int(3.14 * radius ** 2)
print(f"The area of a circle with radius {radius} is {area} meters")

# 36. Make the following using string formatting methods:
a = 8
b = 6

print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")
print(f"{a} / {b} = {a / b}")
print(f"{a} % {b} = {a % b}")
print(f"{a} // {b} = {a // b}")
print(f"{a} ** {b} = {a ** b}")