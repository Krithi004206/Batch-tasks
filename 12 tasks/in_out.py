# "Write Query for the below to get the expected output 

# Element | Sequence
#         A  | 1
#         A  | 2
#         A  | 3
#         A  | 5
#         A  | 6
#         A  | 8
#         A  | 9
#         B  | 11
#         C  | 13
#         C  | 14
#         C  | 15
# Output:
# --------
#         element | min | max
#         A | 1 | 3
#         A | 5 | 6
#         A | 8 | 9
#         B | 11 | 11
#         C | 13 | 15"

import pandas as pd

# -----------------------
# Step 1: Create the DataFrame
# -----------------------
data = {
    'Element': ['A','A','A','A','A','A','A','B','C','C','C'],
    'Sequence': [1,2,3,5,6,8,9,11,13,14,15]
}

df = pd.DataFrame(data)

# -----------------------
# Step 2: Identify consecutive groups
# -----------------------
# Sort by element and sequence just in case
df = df.sort_values(['Element','Sequence']).reset_index(drop=True)

# Create a "group" key: subtracting a range index from sequence gives same value for consecutive sequences
df['group'] = df['Sequence'] - df.groupby('Element').cumcount()

# -----------------------
# Step 3: Aggregate min and max per group (keeping Element)
# -----------------------
result = df.groupby(['Element','group']).agg(
    min=('Sequence','min'),
    max=('Sequence','max')
).reset_index(drop=False)  # keep Element

# Drop the 'group' column if not needed
result = result[['Element','min','max']]

print(result)
