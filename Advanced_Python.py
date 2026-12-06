# Iterator : An iterator is an object that allows you to access elements one by one.
sensors = ["Lidar", "Camera", "Ultrasonic"]
sensor_iterator = iter(sensors)
print(next(sensor_iterator))
print(next(sensor_iterator))
print(next(sensor_iterator))

# Generator : A generator is a special function that produces values one at a time using the yield keyword.
def sensor_data():
    yield 25
    yield 30
    yield 35
    yield 40
data = sensor_data()
print(next(data))    
print(next(data)) 
print(next(data)) 
print(next(data)) 
# sensor data generator:
def lidar_sensor():
    distances = [10, 20, 30, 40, 50]
    for distance in distances:
        yield distance
for value in lidar_sensor():
    print("obstacle distance:", value,"cm")

# Decorators : Is a function that modifies or extends the behaviour of another function without changing its original code.
def my_decorator(func):
    def wrapper():
        print("Robot starting")
        func()
        print("Robot stopping")
    return wrapper
@my_decorator
def robot():
    print("Robot is moving")
robot()
# Executation time decorator:
import time
def calculate_time(func):
    def wrapper():
        start = time.time()
        func()
        end = time.time()
        print("Executation time:", end - start)
    return wrapper
@calculate_time
def robot_Processing():
    for i in range(1000000):
        pass
    print("Robot data processing completed")
robot_Processing()

# Context Manager : A context manager manages resources automatically. python keyword is with .
with open("robot_data.txt", "w") as file:
    file.write("Robot sensor data")
print("File saved successfully")

class Robot:
    def __enter__(self):
        print("Robot system started")
        return self
    def __exit__(self, exc_type, exc_value, traceback):
        print("Robot system stopped")
with Robot():
    print("Robot is operating")

# Concurrency : It allows a program to manage multiple tasks during overlapping periods of time.
# Multithreading: It allows multiple threads to execute within one process.
import threading
import time
def camera():
    for i in range(3):
        print("camera capturing image")
        time.sleep(1)
def lidar():
    for i in range(3):
        print("Lidar scanning")
        time.sleep(1)
t1 = threading.Thread(target=camera)
t2 = threading.Thread(target=lidar)
t1.start()
t2.start()
t1.join()
t2.join()
print("Robot tasks completed")
# Multiprocessing: It uses multiple processes to execute tasks in parallel.
import multiprocessing
def image_processing():
    print("Processing camera image")
def lidar_processing():
    print("Processing Lidar data")
if __name__ == "__main__":
    p1 = multiprocessing.Process(target=image_processing)
    p2 = multiprocessing.Process(target=lidar_processing)
    p1.start()
    p2.start()
    p1.join()
    p2.join()
    print("Processing completed")
# Asynchronous Programming: It allows a program to handle other tasks while waiting for an operation to complete.
import asyncio
async def camera():
    print("Camera started")
    await asyncio.sleep(2)
    print("Camera completed")
async def lidar():
    print("Lidar started")
    await asyncio.sleep(1)
    print("Lidar completed")
async def main():
    await asyncio.gather(camera(), lidar())
asyncio.run(main())                        
