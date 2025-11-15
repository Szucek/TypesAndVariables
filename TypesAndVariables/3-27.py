# A program that calculates the volume and surface area of cuboid
a = int(input('Enter a: '))
b = int(input('Enter b: '))
c = int(input('Enter c: '))
volume = a * b * c
surface_area = 2 * (a * b + a * c + b * c)
print(volume, surface_area)