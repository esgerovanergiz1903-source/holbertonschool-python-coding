#!/usr/bin/python3
import random
number = random.randint(-10000, 10000)
if number < 0:
    last = -(-number % 10)
else:
    last = number % 10
if last > 5:
    text = "greater than 5"
elif last == 0:
    text = "0"
else:
    text = "less than 6 and not 0"
print("Last digit of {} is {} and is {}".format(number, last, text))
