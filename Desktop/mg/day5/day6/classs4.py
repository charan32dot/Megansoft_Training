import copy
 
# Original list with a nested list inside it
original = [1, 2, [3, 4]]
 
# 1. Shallow Copy
shallow = copy.copy(original)  # same as original.copy()
shallow.append(99)                 # top-level change -> safe!
shallow[2].append(5)               # nested change -> affects original!
 
print("Original after shallow:", original)  # [1, 2, [3, 4, 5]]  (inner list changed!)
print("Shallow:               ", shallow)   # [1, 2, [3, 4, 5], 99]