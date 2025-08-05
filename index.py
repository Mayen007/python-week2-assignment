# Create an empty list called my_list
my_list = []

# Append 10,20,30,40 to my_list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

# insert 15 at the second position in the list
my_list.insert(1, 15)

# extend my_list with [50, 60, 70]
my_list.extend([50, 60, 70])
print(my_list)  # Displaying the current list

# Remove the last element from my_list
my_list.pop()

# Sort my_list in ascending order
my_list.sort()

# Find and print the index of the value 30 in my_list
index_of_30 = my_list.index(30)
print(index_of_30)

print(my_list)  # Displaying the final list