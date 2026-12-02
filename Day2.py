# Day 2
import numpy as np
command_string = open("Day_2_Part_1_Input").read()
command_array = list(command_string)
test_commands = {"roygbv":11, "vbgyor":30, "vvvvvv":35, "obbvb":16}
infinite_string = "roygbv" # maybe not like this

# Thoughts:
# strategy 1: make a one directional adjacency matrix 6x6 and read distances off
# strategy 2: something like unwrapping phase for modded distances, not sure how to implement, might help for part 2

adjacency_matrix = np.zeros((6,6))
color_index_map = {"r":0,"o":1,"y":2,"g":3,"b":4,"v":5}  # this is for the adjacency matrix
# first row is distances from red to whatever color, second row is from orange to whatever color, etc.
for row in range(6):
    for col in range(6):
        # omg omg I wanna do a lambda function so bad aaaaaa
        adjacency_matrix[row][col] = color_index_map["r"] # TODO: temp, delete

command_len = len(command_array)
command_index = 0
total_distance = 0

while command_index < command_len-1:
    current_command = command_array[command_index]
    next_command = command_array[command_index+1]
    matrix_row = color_index_map[current_command]
    matrix_col = color_index_map[next_command]
    total_distance += adjacency_matrix[matrix_row][matrix_col]
    command_index += 1

print("Total Distance:",total_distance)
