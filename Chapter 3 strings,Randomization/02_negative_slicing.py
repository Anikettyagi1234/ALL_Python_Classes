name = "mann"

print(name[-4:-1])
print(name[1:4])

print(name[:4])  # is same as print(name[0:4])
print(name[1:])  # is same as print(name[1:4])
print(name[1:4])

# Slicing with Skip Value:

a = "Aniket"
b = a[1:6:4]            # start 1 index valve and stop before 4 index so (O/P:- n = index-1, t index-3)
print(b)

# Advance Slicing
a = "mann"
b = a[:2]      # is same as a 'b=a[0:2]'.
b = a[0:]    # is same as a 'b=a[0:4]'.
