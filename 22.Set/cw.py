# colors = {"red", "blue", "green", "red"}
# print(colors)

# numbers = {2, 4, 2, 6,2,1,6}
# print(numbers)  

# letters = set("heallo")
# print(letters) 

# co = set()
# print(type(co))  to creat empty set  :- ste{}

# colors = {"red", "blue", "green"}
# colors.add("yello")
# colors.add("red")
# print(colors)

# fruits = {"apple", "pear"}
# fruits.update(["orange", "pear"])  #this update useto add multiple valuw in list like extend

# print(fruits)

# numbers = {10, 20, 30}
# numbers.remove(20)   # if value misiin though error
# numbers.discard(99)  # No error, even though 99 is missing
# print(numbers)       # {10, 30} (order may vary)


# numbers.pop()

# print(numbers)

# numbers.clear()
# print(numbers)

# numbers.pop()
# print(numbers)

A = {1, 2, 3, 4}
B = {3, 4, 5}
print(A.union(B))
print(A & B)
print(A-B)
print(B - A)
print(A^B)