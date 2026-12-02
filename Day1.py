# Advent of Code Day 1
data = open("Day_1_Part_1_Data").readlines()
most_common_ids = []

for x in range(len(data)):
    data[x] = int(data[x].strip('\n'))

data.sort()
print(data)
counts = {}
i = 0
current_id = data[0]
current_id_count = 1
while i < len(data)-1:
    if current_id == data[i+1]:
        current_id_count += 1 # look ahead and add to current_id count
        i += 1
    else:
        counts[current_id] = current_id_count
        current_id = data[i+1] # assign new current_id
        current_id_count = 1 # reset current_id count
        i += 1

print("Size of data:", len(data))
print("Unique IDs:",len(counts))

# sorting by value in a dictionary can be done using a sort key
def value_getter(item):
    return item[1]

sorted_counts = sorted(counts.items(), key=value_getter)
print("The most common IDs:",sorted_counts[-1], sorted_counts[-2], sorted_counts[-3])
print(sorted_counts[-1][0]*sorted_counts[-2][0]*sorted_counts[-3][0])
print("The least common IDs:",sorted_counts[0],sorted_counts[1],sorted_counts[2])
print(sorted_counts[0][0]*sorted_counts[1][0]*sorted_counts[2][0])

# I got it right :)
# Enough dopamine to forget about the inefficiency of the code :)
