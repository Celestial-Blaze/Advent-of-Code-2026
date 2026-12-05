# Day 3
# watch me make an O(n^3) algorithm with no shame
# this year it won't make me cry
# character development

# PART 1
# ================================================================================================================
# so we're finding squares

grid = open("Day_3_Input").read().splitlines()
for row in range(len(grid)):
    grid[row] = list(grid[row])
N = len(grid) # appears to be 141 for this input, input happens to be a square grid

# test grid - one square
# grid = [list("#...#"),list("....."),list("....."),list("....."),list("#...#")]
# N = len(grid)

# test grid - 30 squares
# grid = [list("#####"),list("#####"),list("#####"),list("#####"),list("#####")]
# N = len(grid)

# oof how do I get rid of redundant squares
# maybe only look to the right and down? yeah that should do it
# on that note, should I store each found square as a tuple in a list anyway?
# might be useful depending on what part 2 is
# what if... I need the areas of the squares? should I store those just in case too?
# but like I can always edit and rerun code lol

# ALGORITHM:
# start from each "tree", check +nth row, +nth column, +nth row column (that should decimate the complexity a little)
# any time a square found, add to count, save square's index pairs in a tuple for future reference
# so mostly n^2 still, okay fine the nature of the matrix makes it n^3 still
squares = []
square_count = 0

for row in range(N):
    for col in range(N):
        # this is the level we are operating at
        starting_tree = grid[row][col]
        if starting_tree != "#":
            pass
        else:
            # print(f"I found a tree at row {row} and col {col}")
            x = 1
            while x < (N-row) and x < (N-col): # row and col symmetric
                # x is what we are adding to the index
                potential_tree_tr = grid[row][col+x]
                potential_tree_bl = grid[row+x][col]
                potential_tree_br = grid[row+x][col+x]
                # print(f"Checking if there's a square at: [{row}][{col}]={starting_tree}, "
                #       f"[{row}][{col+x}]={potential_tree_tr}, "
                #       f"[{row+x}][{col}]={potential_tree_bl}, "
                #       f"[{row+x}][{col+x}]={potential_tree_br}")
                if potential_tree_tr == "#" and potential_tree_bl == "#" and potential_tree_br == "#":
                    # index order: top left, top right, bottom left, bottom right
                    squares.append([[row, col], [row, col+x], [row+x, col], [row+x, col+x]])
                    square_count += 1
                else:
                    pass
                x += 1

for square in squares:
    print(square)
print(square_count)

# PART 2
# ================================================================================================================
# okay no this is way too hard
# we can have diagonal squares??? like rotated??? bro no, I'll deal with this later
