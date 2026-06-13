from math import pi

def areaOfQuadrilateral(length, width, area):
    area = length * width
    print(area)

def perimeterOfQuadrilateral(length, width, perimeter):
    perimeter = 2 * (length + width)
    print(perimeter)

def areaOfCircle(radius):
    area = pi * radius ** 2
    print(area)

def circumferenceOfCircle(radius):
    circumference = 2 * pi * radius
    print(circumference)

def areaOfTraingle(base, height):
    area = 0.5 * base * height
    print(area)

def perimeterOfTriangle(side1, side2, side3):
    perimeter = side1 + side2 + side3
    print(perimeter)

def areaOfTrapezium(base1, base2, height):
    area = 0.5 * (base1 + base2) * height
    print(area)

def perimeterOfTrapezium(side1, side2, side3, side4):
    perimeter = side1 + side2 + side3 + side4
    print(perimeter)

def areaOfParellalogram(base, height):
    area = base * height
    print(area)

def perimeterOfParellalogram(side1, side2):
    perimeter = 2 * (side1 + side2)
    print(perimeter)
