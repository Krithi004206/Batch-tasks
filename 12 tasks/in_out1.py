# "Write Python code to get expected output for the below input

# input = [1,2,(1,3),{1,3,5,6},[1,5,7]]
 
# output = [1,2,1,3,1,3,5,6,1,5,7]"

# Input
input_list = [1, 2, (1, 3), {1, 3, 5, 6}, [1, 5, 7]]

# Output list
output_list = []

# Iterate and flatten
for item in input_list:
    if isinstance(item, int):  # if integer, append directly
        output_list.append(item)
    elif isinstance(item, (tuple, list, set)):  # if tuple, list, or set
        output_list.extend(sorted(item) if isinstance(item, set) else item)  # sort set to keep consistent order
    else:
        pass  # ignore other types if any

print(output_list)
