# Basics:
print("Darshan.")
print("Age is 18 years.")
print(55)
print(55+45)
print(55-45)
print(55*45)
print(55/45)
print(55%45)

# Variables:
name = "Darshan"
age = 18
weight = 55.5
old = False
a = None
print("My name is " + name)
print("I am " + str(age) + " years old.")
print("My weight is " + str(weight) + " kg.")

# Data Types:
print(type(name))
print(type(age))
print(type(weight))
print(type(old))
print(type(a))

# Expression Executation:
# string & numeric values can operate together with *
A,B = 2,3
Txt = "@"
print(2*Txt*3)

# string and string can operate with +[concadination]
A,B = "2",3
Txt = "@"
print((A+Txt)*B)

# numeric values can operate with all arthmetic operaters
A,B = 2,3
C = 4
print(A+B*C)

# Arthmetic expression with integer & float will result in float
A,B = 10,5.0
print(A*B)

# Result of division operator with two integer will be float
A,B = 10,5.0
print(A/B)

# Integer division with float & int will give int displayed as float
A,B = 1.5,3
print(A//B)

# Type Conversion(Automatically):
a = 50
b = 50.25
c = a+b
print(c)

# Type Casting(Manually):
a = int(2.25)
b = 50
c = a+b
print(c)

# I/P & O/P :
name = input("Enter your name: ")
age = input("Enter your age: ")
print("My name is " + name + " and I am " + age + " years old.")

# Operators:
# Arthmetic Operators:
a = 45
b = 85
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a%b)
print(a**b)
print(a//b)

# Comparison/Relational Operators:
a = 45
b = 85
print(a==b)
print(a!=b)
print(a<b)
print(a>b)
print(a<=b)
print(a>=b)

# Assignment Operators:
num = 10
num += 5
print(num)
num -= 5
print(num)
num *= 5
print(num)
num /= 5
print(num)
num %= 5
print(num)
num **= 5
print(num)
num //= 5
print(num)

# Logical Operators:
# NOT operator:
a = 50
b = 40
print(not(a>b))
print(not(a<b))

# AND operator:
val1 = True
val2 = True
print(val1 and val2)

val1 = False
val2 = False
print(val1 and val2)

val1 = True
val2 = False
print(val1 and val2)

val1 = False
val2 = True
print(val1 and val2)

# OR operator:
val1 = True
val2 = True
print(val1 or val2)

val1 = False
val2 = False
print(val1 or val2)

val1 = True
val2 = False
print(val1 or val2)

val1 = False
val2 = True
print(val1 or val2)

# String:
str1 = "Darshan"
str2 = "Chettralli matt"
final_str = (str1 + " " + str2)
print(final_str)

# Length of string:
str1 = "Darshan"
len1 = len(str1)
print(len1)
str2 = "Chettralli matt"
len2 = len(str2)
print(len2)
final_str = (str1 + " " + str2)
final_str = len(final_str)
print(final_str)

# Indexing of string:
str = "Darshan Chettralli matt"
ch_str = str[18]
print(ch_str)

# Slicing of string:    # Ending index is not included
str = "Darshan Chettralli matt"
print(str[2:5])
print(str[:5])
print(str[2:])
print(str[2:len(str)])

# Slicing of string (Negative Index):
str = "Darshan Chettralli matt"
print(str[-2:-5])
print(str[:-5])
print(str[-2:])
print(str[-2:len(str)])

# String Functions:
str = "Darshan Chettralli matt"
str.endswith("matt")
print(str.endswith("matt"))

# Capitalizes 1st Char:
print(str.capitalize())
print(str)
str = str.capitalize()
print(str)
str = "Darshan Chettralli matt"
print(str.replace("a","f"))
str = "Darshan Chettralli matt"
print(str.find("l"))          # returns 1st index of 1st occurrance
str = "Darshan Chettralli matt Chettralli matt"
print(str.count("Chettralli matt"))

# Conditional Statements:

# Robot Obstacle Detection System:
distance = float(input("Enter obstacle distance in cm:"))
battery = int(input("Enter battery percentage:"))
sensor_status = "active"
# 1. simple if statement:
if distance < 20:
    print("Obstacle detected!")
# 2. if-else statement:
if distance >= 20:
    print("No obstacle detected!(path is clear)")
else:
    print("Obstacle detected!(stop the robot)")
# 3. if-elif-else statement:
if distance < 10:
    print("Obstacle detected!(Emergency stop the robot)")
elif distance < 30:
    print("Obstacle detected!(Slow down the robot)")
elif distance < 100:
    print("Obstacle detected!(move slowly)")
else:
    print("No obstacle detected!(move the robot at normal speed)")
# 4. Nested if statement:
if sensor_status == "active":
    if battery > 20:
        print("Sensor is active and battery is sufficient!(robot is ready)")
    else:
        print("Sensor is active but battery is low!(charge the battery)")
else:
    print("Sensor is inactive!(sensor failure)")
# 5. Logical AND operator:
if distance > 30 and battery >20:
    print("Path is clear and battery is sufficient!(robot can move safely)")
# 6. Logical OR operator:
if distance < 10 or battery <10:
    print("Obstacle detected or battery is low!(robot cannot move safely)")
# 7. Logical NOT operator:
if not sensor_status == "inactive":
    print("Sensor is active!(robot can move safely)")
# 8. Membership operator:
robot_modes = ["AUTO", "MANUAL", "STOP"]
mode = input("Enter robot mode:").upper()
if mode in robot_modes:
    print("Robot mode is valid!(robot can operate in this mode):",mode)
else:
    print("Robot mode is invalid!(robot cannot operate in this mode)")
# 9. Combined conditional statements:
if distance >= 30 and battery >= 30 and mode == "AUTO":
    print("Autonomous navigation enabled!(robot can move safely in AUTO mode)")
else:
    print("Autonomous navigation disabled!(robot cannot move safely in AUTO mode)")  

# Loops:     

# Robot Sensor Monitoring System:                             
                      




