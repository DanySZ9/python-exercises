age = 20
height = 165
area = 4 + 4j

# CALCULATE THE AREA OF A TRIANGLE #
base = int(input('Enter base: '))
height = int(input('Enter height: '))

area_tri = int(0.5 * base * height)

print('The area of the triangle is', area_tri)

# CALCULATE THE PERIMETER OF THE TRIANGLE #
a = int(input('Enter side a: '))
b = int(input('Enter side b: '))
c = int(input('Enter side c: '))

per_tri = a + b + c

print('The perimeter of the triangle is', per_tri)

# GET LENGHT AND WIDTH OF A RECTANGLE #
lenght = float(input('Enter rectangle lenght: '))
width = float(input('Enter rectangle width: '))

area_rect = lenght * width
per_rect = 2 * (lenght + width)

print('Rectangle Perimeter:', area_rect)
print('Rectangle Perimeter:', per_rect)

# GET RADIUS OF A CIRCLE #
radius = float(input('Enter circle radius: '))
pi = 3.14

area_circle = pi * (radius ** 2)
circum = 2 * pi * radius

print('Area Circle:', area, 'Circumference:', circum)

# CALCULATE THE SLOPE y = 2x -2 #
m_task8 = 2
b = -2 

x_inter = -b/m_task8
y_inter = b

print('Slope:', m_task8)
print('X-Interception:', x_inter)
print('Y-Interception', y_inter)

# FIND THE SLOPE AND EUCLIDEAN DISTANCE BETWEEN THE POINTS #
import math

x1, y1 = 2, 2
x2, y2 = 6, 10
m_task9 = (y2 - y1) / (x2 - x1)

e_fisrtPart = (x2 - x1) ** 2
e_secondPart = (y2 -y1) ** 2

distance = math.sqrt(e_fisrtPart + e_secondPart)

print('Slope:', m_task9)
print('Euclidean distance:', distance)
print('==================')
print('Sloop Task 8 =', m_task8)
print('Sloop Task 9 =', m_task9)
print('==================')

# CALCULATE THE VALUE OF (y = x^2 + 6x + 9) #
# Try to use different x values and figure out at what x value y is going to be 0.

for x in range(-6, 2):
    y = x**2+6*x+9
    if y == 0: 
        print('x =', x)
        break

for x in range(-6, 2):
    y = x**2+6*x+9
    print(f'x: {x} | y: {y}')

# LENGTH #
language = 'python'
creature = 'dragon'
print(len(language) < len(creature))

# AND OPERATOR
if "on" in language and creature:
    print(True)
else:
    print(False)

# IN OPERATOR
if "jargon" in "I hope this course is not full of jargon.":
    print('The word is there.')
else:
    print('The word is not there.')

# CONVERT TEXT AND VALUES #
print('python')
print(len('python'))
print(float(len('python')))
print(str(float(len('python'))))

text = 'python'
print(type(text))
print(type(len(text)))
print(type(float(len(text))))
print(type(str(float(len(text)))))

# EVEN AND ODD NUMBER #
number = int(input('Enter a number: '))
remainder = int(number % 2)

if remainder == 0:
    print('Even number')
else:
    print('Odd number')

# CHECK FLOOR DIVISION EQUAL TO THE INT #
if 7 // 3 == int(2.7):
    print('YES')
else:
    print('NO')

# CHECK TYPE OF DATA #
if '10' == 10:
    print('Same')
else:
    print('Not same')

if int('9.8') == 10:
    print("It's the same type.")
else:
    print("It's not the same type.")

# CALCULATE THE PAY OF USERS #

hours = int(input('Enter the hours: '))
rate = float(input('Enter the rate per hour: '))
pay = float(hours * rate)

print(f"Your weekly earning is ${pay} dollars.")

# CALCULATE THE NUMBER OF SECONDS A PERSON CAN LIVE. # 
years = int(input('Enter the total of years that a person can live: '))
sec_per_year = 365 * 24 * 60 * 60
sec_lived = years * sec_per_year

print(f'You have lived for {sec_lived} seconds.')

# TABLE # 

counter = 1
while counter <= 5:
    number = 1
    print(counter, end=" ")
    for i in range(4):
        operacion = counter * number
        number = operacion
        print(number, end=" ")

    print()
            
    counter += 1