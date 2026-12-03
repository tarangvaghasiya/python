# fruits = ["apple", "banana", "mango", "orange"]

# print(fruits[0])  # apple
# print(fruits[1])  # banana
# print(fruits[3])  # orange
#############################################################
# numbers = [10, 20, 30, 40]

# for number in numbers:
#     print(number)
############################################################
# numbers = [10, 20, 30]
# numbers.append(40)

# print(numbers)
# # [10, 20, 30, 40]

#################################################################

# numbers = [10, 20]
# numbers.append([30, 40])

# print(numbers)
# # [10, 20, [30, 40]]

#################################################################

# fruits = ["apple", "mango"]

# fruits.insert(1, "banana")

# print(fruits)
# # ['apple', 'banana', 'mango']

####################################################################

# numbers = [10, 20, 30, 40]

# del numbers[1]//delet number by index

# print(numbers)
# # [10, 30, 40]

############################################################################################

# numbers = [10, 20, 30]

# numbers.clear() // clear whole list

# print(numbers)
# # []

# num = [1,2,3,4,5,6,7,8,9]
# le = num
# print(num)

# s = "sasaasu"
# print(s[-4:-1])

# numbers = [30, 10, 20, 10]

# print(numbers.count(10))  # 2
# print(numbers.index(20))  # 2

# numbers.sort()
# print(numbers)            

# numbers.reverse()
# print(numbers)

# matrix = [
#     [80, 75, 90],
#     [65, 85, 70],
#     [95, 90, 88]
# ]

# for i in range(len(matrix)):
#     sum = 0
#     for j in range(len(matrix[i])):
#         sum += matrix[j][i]
#     print(sum/len(matrix))


# mat = [
#     [1, 2, 3, 4],
#     [5, 6, 7, 8],
#     [9, 10, 11, 12]
# ]

# for i in range(4):
#     print(mat[0][i], end=" ")
    

# for i in range(1, 3):
#     print(mat[i][3], end=" ")

# for i in range(2, -1, -1):
#     print(mat[2][i], end=" ")

# print(mat[1][0], mat[1][1], mat[1][2])

# for i in range(len(mat)):
#     print(mat[i][0],end=" ")
# for j in range(len(mat) -1,-1,-1):
#     print(mat[j][1],end=" ")
# for k in range(len(mat)):
#     print(mat[k][2],end=" ")
# for m in range(len(mat) -1,-1,-1):
#     print(mat[m][3],end=" ")

# mat = [
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]

# for i in range(len(mat)):
#     if i%2 == 0:
#         for j in range(len(mat[i])):
#             print(mat[j][i],end=" ")
#         print()
#     else:
#         for k in range(len(mat[i])-1,-1,-1):
#             print(mat[k][i],end=" ")
#         print()
