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
sensor_data = [45,30,18,12,50,60]
# 1. For loop:
print("Reading sensor data:")
for distance in sensor_data:
    print("Distance:",distance,"cm")
# 2. Range function:
print("\nRobot movement steps:")
for step in range(1,6):
    print("Robot movement Step:",step)  
# 3. While loop:
battery = 100
while battery > 0:
    print("Battery:",battery,"%")
    battery -= 25
print("Battery empty")
# 4. Break statement:
print("\nEmergency obstacle detection:")
for distance in sensor_data:
    if distance < 15:
        print("Emergency stop at:",distance,"cm")
        break
# 5. Continue statement:
print("\nValid sensor readings:")
for distance in sensor_data:
    if distance < 15:
        continue
    print(distance)
# 6. Nested loops:
print("\nMultiple robot sensors:")
robots = ["Robot A","Robot B"]
sensors = ["Ultrasonic","Infrared","Lidar"]
for robot in robots:
    for sensor in sensors:
        print(robot,"using", sensor) 
# 7. Enumerate:
print("\nSensor numbers:")
for index, value in enumerate(sensor_data):
    print("Sensor",index + 1,"=",value)
# 8. Zip
temperatures = [30, 32, 29, 35, 31]
for distance, temperature in zip(sensor_data, temperatures):
    print("Distance:",distance, "Temperature:",temperature)
# 9. Pass statement:
for sensor in sensors:
    if sensor == "Lidar":
        pass       # Add Lidar processing later
    else:
        print("processing:",sensor)
# 10. Find average sensor reading 
total = 0
for value in sensor_data:
    total += value
average = total / len(sensor_data)
print("Average distance:",average,"cm")        

# Functions:

# Robot Control System Using Functions:
# 1. Basic Function:
def start_robot():
    print("Robot started.")
start_robot()
# 2. Function with Parameters:  
def move_robot(direction):
    print("Robot moving:",direction)
move_robot("Forward")
# 3. Function with return:
def calculate_distance(speed, time):
    distance = speed * time
    return distance
result = calculate_distance(5, 10)
print("Distance traveled:",result,"meters")
# 4. Default arguments:
def set_speed(speed=5):
    print("Robot speed set to:",speed,"m/s")
set_speed()
set_speed(10)
# 5. Keyword arguments:
def robot_status(name, battery):
    print(name, "Battery: ", battery)
robot_status(name = "Robot A", battery = 85)
# 6. Positional arguments:
def calculate_power(voltage, current):
    return voltage * current
power = calculate_power(12, 2)
print("Motor power: ", power, "W")
# 7. *args - Multiple arguments:
def calculate_average(*readings):
    return sum(readings) / len(readings)
average = calculate_average(20, 30, 40, 50)
print("Average sensor reading:",average) 
# 8. **kwargs - Multiple keyword arguments:
def robot_config(**settings):
    for key, value in settings.items():
        print(key, ":", value)
robot_config(
    speed = 10,
    mode = "AUTO",
    battery = 90,
    sensor = "Lidar"
)        
# 9. Lambda function:
square = lambda number: number ** 2
print("Square:",square(5))
# 10. Local & global scope:
robot_name = "Autonomous Robot"
def show_robot():
    local_speed = 10
    print(robot_name)
    print("Speed:",local_speed,"m/s")
show_robot()
# 11. Recursive function:
def countdown(number):
    if number <= 0:
        print("Robot stopped.")
        return
    print("Countdown:",number)
    countdown(number - 1)
countdown(5)
# 12. Robotics application - Obstacle decision function:
def obstacle_decision(distance):
    if distance < 15:
        return "STOP"
    elif distance < 40:
        return "SLOW DOWN"
    else:
        return "MOVE FORWARD"
decision = obstacle_decision(25)
print("Robot Decision:",decision)  

# Lists:
marks = [85, 90, 78, 92, 88]
print(marks)
print(type(marks))
print(marks[0])
print(marks[1])
print(marks[2])
print(marks[3])
print(marks[4])
print(len(marks))
student = ["Darshan",98.0 ,19, "Davangere"]
print(student)
print(student[3])
# List slicing:
marks = [85, 90, 78, 92, 88]
print(marks[1:3])
print(marks[:2])
print(marks[1:])
print(marks[1:len(marks)])
print(marks[-3:-1])
# List Methods:
list = [2, 1, 5]
list.append(4)
print(list)
list.sort()
print(list)
list.sort(reverse = True)
print(list)
list.reverse()
print(list)
list.insert(3, 5)
print(list)
list.copy()
print(list)
list = [2, 1, 3, 1]
list.remove(1)
print(list)    
list = [2, 1, 3, 1]
list.pop(2)
print(list)

# Tuples:
tup = (2, 1, 3, 1)
print(tup)
print(type(tup))
print(tup[0])
print(tup[1])
print(tup[2])
print(tup[3])
print(tup[1:3])
tup = ()
print(tup)
print(type(tup))
tup = (2,)
print(tup)  
print(type(tup))
# Tuples Methods:
tup = (2, 1, 3, 1)
print(tup.index(1))
print(tup.count(1))

# Dictionary:
info = {
    "key" : "value",
    "name" : "Darshan",
    "learning" : "coding",
}
print(info)
print(type(info))
info["name"] = "Chethan"
print(info)
null_dict = {}
null_dict["name"] = "Darshan"
print(null_dict)
# Nested Dictionaries:
Student = {
    "name" : "Rohit",
    "Subjects" : {
        "phy" : 99,
        "chem" : 90,
        "math" : 99,
        }
}
print(Student)
print(Student["Subjects"])
print(Student["Subjects"]["math"])
# Dictionary methods:
print(Student.keys())
print(list(Student.keys()))
print(len(Student.keys()))
print(Student.values())
print(Student.items())
Student.get("key")
print(Student)
Student.update(total_marks = 288)
print(Student)

# Sets:
collection = {1, 2, 2, 3, 3, 4, "hello", "hello", "world", 5}
print(collection)
print(type(collection))
print(len(collection))
collection = set()
print(type(collection))
# Set Methods:
collection = set()
collection.add(1)
collection.add(2)
collection.add(2)
collection.add("Darshan")
collection.add((1, 2, 3))
print(collection)
collection.remove(2)
print(collection)
collection.clear()
print(len(collection))
collection = {"hello", "hello", "world"}
print(collection.pop())
print(collection.pop())
set1 = {1, 2, 3}
set2 = {2, 3, 4}
print(set1.union(set2))
print(set1.intersection(set2))

 