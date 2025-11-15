# A program to calculate volume and surface area of a cube
cube_side = int(input('Enter cube side: '))
cube_volume = cube_side ** 3
cube_surface_area = 6 * (cube_side ** 2)
print(cube_volume, cube_surface_area)