#1

# info = {
#     "name" : "tarang",
#     "age" : 17
# }
# print(info)

#2

# info = {
#     "name" : "tarang",
#     "age" : 17,
#     "city" : "surat"
# }
# print(info["city"])

#3

# pro = {
#     "item" : "pen",
#     "price" : 10
# }
# pro["price"] = 15

# print(pro)

#4

# a = {
#     "name" : "mina"
# }

# a["course"] = "python"
# print(a)

#5

# colo = {
#     "red" : "#f00",
#     "green" : "#0f0",
#     "blue" : "#00f"
# }

# colo.pop("green")
# print(colo)

#6

# mark = {
#     "math" : 90,
#     "science" : 85,
#     "english" : 88
# }

# for key, value in mark.items():
#     print(key, value)

#7

data = {'name': 'Arun', 'age': 20}



#8

# pro = {
#     "book" : 120,
#     "pen" : 15,
#     "bag": 500
# }
# sum = 0
# for s in pro.values():
#     sum += s

# print(sum)

#9

# a = {
#     "a":1,
#     "b":2
# }
# b = {
#     "b" :5,
#     "c":3
# }

# print(a + b)

#10

# words = ["apple" , "pear","apple","mango","pear","apple"]
# count = {}
# for word in words:
#     if word in count:
#         count[word] = count[word] + 1
#     else:
#         count[word] = 1
# print(count)

#11

#  students = {'Asha': 82, 'Ravi': 95, 'Mina': 88}

# highest = 0
# name = ""

# for student in students:
#     if students[student] > highest:
#         highest = students[student]
#         name = student

# print(name, highest)

#12

# students = {
#     'Asha': {'Math': 90, 'Science': 85},
#     'Ravi': {'Math': 78, 'Science': 92}
# }

# name = input("Enter student name: ")
# subject = input("Enter subject: ")

# print(students[name][subject])

#13

# students = {'Asha': 101, 'Ravi': 102, 'Mina': 103}

# new_dict = {}

# for name in students:
#     id = students[name]
#     new_dict[id] = name

# print(new_dict)

#14

# products = {'tea': 40, 'coffee': 80, 'juice': 60, 'water': 20}

# minimum = int(input("Enter minimum price: "))

# names = []

# for product in products:
#     if products[product] >= minimum:
#         names.append(product)

# names.sort()

# for name in names:
#     print(name)

#15

# departments = {
#     'Sales': ['Asha', 'Ravi'],
#     'Tech': ['Mina', 'Ravi']
# }

# employees = {}

# for department in departments:
#     for employee in departments[department]:
#         if employee in employees:
#             employees[employee] = employees[employee] + ", " + department
#         else:
#             employees[employee] = department

# names = list(employees.keys())
# names.sort()

# for name in names:
#     print(name + ": " + employees[name])