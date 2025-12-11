# squares_list = [x**2 for x in range(11)]
# print(squares_list)
# cube_list=[y**3 for y in range(11)]
# print(cube_list)
squares_gen = (x**2 for x in range(10))
print(squares_gen)