#Arrays : It is a collection of elements of same data type stored at contiguous memory locations.

# Creation
array = [] #empty array
print(array)
arr = [10, 20, 30, 40] #with initial values
print(arr)

#array using range function
a = list(range(6))
print(a)
b = list(range(1,6))
print(b)

#repeating elements
c = [0]*5
print(c)

# Accessing elements
# Indexing
e = [10, 20, 30, 40]
print(e[0])   # 10
print(e[-1])  # 40

#Slicing
# arr[start:end:step]

f = [1, 2, 3, 4, 5]
print(f[1:4])    # [2, 3, 4]
print(f[:3])     # [1, 2, 3]
print(f[::-1])   # reverse


# Updating Elements
# update by index
g = [1,2,3,4,5]
g[1] = 99
g[1:3] = [7,8]


#Traversing array
# using loop
for x in g:
    print(x)

#using index
for i in range(len(g)):
    print(g[i])

#  Using enumerate (BEST for interviews)
for index, value in enumerate(g):
    print(index, value)


# Common Array Methods (VERY IMPORTANT)
arr = [100, 200, 300, 400, 500]
arr.append(10) # add at end
arr.insert(2, 99) #insert(index, value)
arr.extend([4, 5, 6]) # extend(iterable)
arr.pop()      # removes last
arr.pop(1)     # removes index 1
arr.remove(300) # remove(value)
i = arr.index(400) #index(value)
arr.count(100) #count(value)
arr.clear()


# Common interview pitfall question
new = [[0]*3]*3
print(new)
new[0][0] = 1
print(new)

""" What’s Really Happening (Memory Concept)
inner = [0, 0, 0]
arr = [inner, inner, inner]


So:

arr[0], arr[1], arr[2]
👉 all point to the same list object

This is called shallow copying with shared references."""


#Correct Way (INTERVIEW-SAFE)
d = [[0] * 3 for _ in range(3)]
d[0][0] = 1
print(d)

# One-Line Interview Explanation (Memorize This)
# "[[0]*3]*3 creates multiple references to the same inner list, so modifying one row affects all rows. List comprehension creates independent lists."


