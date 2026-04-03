import math
choice = int(input("Give us a degree input:\n"))
rad = math.radians(choice)
x = math.sin(rad)
y = math.cos(rad)
z = math.tan(rad)
print("The sin of", choice, "is", x)
print("The cos of", choice, "is", y)
print("The tan of", choice, "is", z)
