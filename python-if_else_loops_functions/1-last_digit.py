#!/usr/bin/python3
import random
number = random.randint(-10000, 10000)
number1 = str(number)

if int(number1[-1]) == 0:
    print(f"Last digit of {number} is 0 and is 0")
elif number < 0:
    print(f"Last digit of {number} is -{number1[-1]}", end=" ")
    print("and is less than 6 and not 0")
elif int(number1[-1]) > 5:
    print(f"Last digit of {number} is {number1[-1]}", end=" ")
    print("and is greater than 5")
else:
    print(f"Last digit of {number} is {number1[-1]}", end=" ")
    print("and is less than 6 and not 0")
