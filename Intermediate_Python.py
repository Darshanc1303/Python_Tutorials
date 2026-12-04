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