#!/usr/bin/python3
import random
number = random.randint(-10000, 10000)
number1 = str(number)
if number < 0:
    if -1*int(number1[-1]) < 6 and int(number1[-1]) != 0:
        print(f"Last digit of {number} is -{number1[-1]} and is less than 6 and not 0")
    if -1*int(number1[-1]) > 6 and int(number1[-1]) != 0:
        print(f"Last digit of {number} is -{number1[-1]} and is greater than 5")

elif number > 1:
    if int(number1[-1]) < 6 and int(number1[-1]) != 0:
        print(f"Last digit of {number} is {number1[-1]} and is less than 6 and not 0")
    if int(number1[-1]) > 6 and int(number1[-1]) != 0:
        print(f"Last digit of {number} is {number1[-1]} and is greater than 5")

else:
    print(f"Last digit of {number} is {number} and is {number}")
