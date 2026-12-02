# Day 2
import numpy as np
command_string = open("Day_2_Part_1_Input").read()
test_commands = {"roygbv":11, "vbgyor":30, "vvvvvv":35, "obbvb":16}
# command_string = "roygbv"
command_array = list(command_string)
print(command_array)

infinite_commands = ["r","o","y","g","b","v","r","o","y","g","b","v"]
infinite_string = "roygbvroygbvroygbv"

# Thoughts:
# strategy 1: make a one directional adjacency matrix 6x6 and read distances off
# strategy 2: something like unwrapping phase for modded distances, not sure how to implement, might help for part 2

adjacency_matrix = np.zeros((6,6))
color_index_map = {"r":0,"o":1,"y":2,"g":3,"b":4,"v":5}  # this is for the adjacency matrix
# first row is distances from red to whatever color, second row is from orange to whatever color, etc.
for row in range(6):
    for col in range(6):
        # omg omg I wanna do a lambda function so bad aaaaaa
        current_index = color_index_map[infinite_commands[row]] # starting color
        target_string = infinite_commands[col]
        distance = 0
        if infinite_commands[current_index]==target_string: # in the case that it is the same color as previous
            distance += 6
        while current_index < len(infinite_commands) and infinite_commands[current_index]!=target_string:
            current_index += 1
            distance += 1
        adjacency_matrix[row][col] = distance

print(infinite_commands)
print(adjacency_matrix)

command_array.insert(0,"r")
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

# part 2, custom sorting
sort_map = {"r":0,"v":1,"b":2,"g":3,"y":4,"o":5}
sorted_command_array = sorted(command_array,key=lambda command:sort_map[command])
print(sorted_command_array)

command_index = 0
total_distance = 0

while command_index < command_len-1:
    current_command = sorted_command_array[command_index]
    next_command = sorted_command_array[command_index+1]
    matrix_row = color_index_map[current_command]
    matrix_col = color_index_map[next_command]
    total_distance += adjacency_matrix[matrix_row][matrix_col]
    command_index += 1

print("Total Sorted Distance:",total_distance)
# I did it :)
