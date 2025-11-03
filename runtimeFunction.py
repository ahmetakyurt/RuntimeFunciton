import time
import sys

def seeTimer(func):
    """
    Returns a function that measures the runtime of a given function.
    """
    def timeWrapper(*args, **kwargs):
        timeStart = time.time()
        try:
            result = func(*args, **kwargs)
        except:
            print("There is something wrong!")
            sys.exit(1)
        timefinish = time.time()
        runningTime = timefinish - timeStart

        print(f"{func.__name__} runned within: {runningTime:8f} seconds" )

        return result
    
    return timeWrapper

def multiplyIt(number1=None, number2=None):
    
    return number1*number2


print("Welcome to runtime Funciton!")
print("Enter numbers so that you can test the runtime of the function")

try:
    number1 = int(input("Number1: "))
    number2 = int(input("Number2: "))
except:
    print("Enter valid numbers")
    sys.exit(1)

operation = seeTimer(multiplyIt)
result = operation(number1, number2)

print(f"The result is: {result}")

