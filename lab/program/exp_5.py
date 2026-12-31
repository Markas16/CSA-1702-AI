
a = [10, 20, 30, 40]
b = [50, 60]

nested = [a, b]

print("Nested list:", nested)
print("Length:", len(a))
print("Concatenation:", a + b)
print("Membership:", 20 in a)

print("Iteration:")
for x in a:
    print(x)

print("Indexing:", a[1])
print("Slicing:", a[1:3])
