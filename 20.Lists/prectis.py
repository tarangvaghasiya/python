#1

# num = [1,2,3,4,5]
# print(num[0])
# print(num[len(num) -1 ])

#2

# name = ["tarang" ,"lavya","raju","bhopo","jalyo"]
# name[1] = "rutank"
# print(name)

#3

# num = [10,20,30,40]
# for numbers in num:
#     print(numbers)

#4

# name = ["tarang" , "vaghasiya"]
# name.append("killer")
# print(name)
# name.insert(1,"420")
# print(name)
# name.extend("bapuuu")
# print(name)

#5

# name = ["tarang" ,"lavya","raju","bhopo","jalyo"]

# name.remove("jalyo")  // remove targeted element
# print(name)
# name.pop() // remove last element
# print(name)

#6

# fruits = ["apple", "banana", "mango", "orange"]
# print ("apple" in fruits)

#7

# fruits = ["apple", "banana", "mango", "orange"]

# print(len(fruits))

#9

# num = [1,2,3,4,5,6,7,8]
# print(num[::2])

#10

# num = [1,2,3,4,5,6,7,8,9]
# print(num[::-1])

#11

# mat = [
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]

# print(mat[1][1])

#12

# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# for row in matrix:
#     for value in row:
#         print(value,end=" ")
#     print()

#13

# matrix = [
#     [10,20],
#     [30,40]
# ]

# sum =0
# for row in matrix:
#     for value in row:
#         sum += value
    
# print(sum)

#14

# matrix1 = [
#     [1, 2],
#     [3, 4]
# ]

# matrix2 = [
#     [5, 6],
#     [7, 8]
# ]

# result = []

# for i in range(2):
#     row = []
#     for j in range(2):
#         row.append(matrix1[i][j] + matrix2[i][j])
#     result.append(row)

# print(result)
# for i in range(2):
#     for j in range(2):
#         print(result[i][j], end="\t")
#     print()