# Object-Oriented Programming(OOP):

# Define a class for a robot
class Robot:
    # Attributes of the class
    def __init__(self, name, speed):
        self.name = name
        self.speed = speed  # cm/s
        self.is_moving = False
    # Methods(behaviors) to start the robot
    def move_forward(self):
        self.is_moving = True
        print(f"{self.name} is moving forward at {self.speed} cm/s.")
    def stop(self):
        self.is_moving = False
        print(f"{self.name} has stopped")

# Define a Objects for a robot
robot1 = Robot("Turtlebot",50)
robot2 = Robot("DiffBot",70)
robot3 = Robot("clearpath Warthog",100)

# Access attributes
print(robot1.name)
print(robot1.speed)

# Call methods
robot1.move_forward()
robot1.stop()

# Practical Robotics Example
class MobileRobot:
    def __init__(self, name, speed, wheel_diameter):
        # Attributes
        self.name = name
        self.speed = speed  # cm/s
        self.wheel_diameter = wheel_diameter  # cm
        self.position = (0, 0)
        self.direction = 0  # degrees
        self.is_moving = False

    def move_forward(self, distance):
        self.is_moving = True
        print(f"{self.name} moving {distance}cm forward at {self.speed} cm/s")
        self.position = (self.position[0] + distance, self.position[1])

    def turn(self, angle):
        print(f"{self.name} turning {angle} degrees")
        self.direction = (self.direction + angle) % 360

    def stop(self):
        self.is_moving = False
        print(f"{self.name} stopped at position {self.position}")

    def get_status(self):
        return f"{self.name} - position: {self.position}, Direction: {self.direction}"

# Create robot objects
turtlebot = MobileRobot("TurtleBot3", 50, 7.0)
roomba = MobileRobot("Roomba", 30, 8.5)

# Use the objects
turtlebot.move_forward(100)
turtlebot.turn(90)
turtlebot.move_forward(50)
print(turtlebot.get_status())

roomba.move_forward(200)
roomba.turn(45)
print(roomba.get_status())

# Inheritance:
class Robot:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"I am {self.name}")

class MobileRobot(Robot):    # Inherits from robot
    def move(self):
        print(f"{self.name} is moving")

mobile = MobileRobot("TurtleBot")
mobile.introduce()   # Uses inherited method
mobile.move()   # Uses own method

# Encapsulation:
class Motor:
    def __init__(self):
        self._rpm = 0   # private attribute

    def set_speed(self, rpm):
        if rpm <= 300:
            self._rpm = rpm
        else:
            print("speed too high!")        


# Exception Handling:            