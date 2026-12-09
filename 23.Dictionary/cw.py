# book = {
#     "title": "The Blue Fox",
#     "pages": 240,
#     "available": True
# }

# print(book)


# student = {
#     "name": "Tarang",
#     "age": 20,
#     "city": "Kalol"
# }

# student.pop("age")

# print(student)


# student = {
#     "name": "Tarang",
#     "age": 20,
#     "city": "Kalol"
# }

# student.popitem()

# print(student)

# student = {
#     "name": "Tarang",
#     "age": 20
# }

# student.update({"city": "Kalol", "age": 21})

# print(student)

# student = {
#     "name": "Tarang",
#     "age": 20,
#     "city": "Kalol"
# }

# student.clear()

# print(student)


# student = {
#     "name": "Tarang",
#     "age": 20,
#     "city": "Kalol"
# }

# del student["age"]

# print(student)

# student = {
#     "name": "Tarang",
#     "age": 20
# }

# del student

# print(student)
# dicts={}
# str=input("enetr a name:")
# while True:
#     if(str in dicts):
#         dicts[str]+=1
#     else:
#         dicts[str]=1
    
#     print(dicts)
#     stop=input("Do you want to stop(y/n):")
#     if(stop=="y"):
#         break
#     str=input("enetr a name:") 


# str = input("Enter any string:-").lower().strip()
# a={}

# for i in str:
#     if i in a:
        
#         a[i]+=1
#     else:
#         a[i]=1

# print(a)


a=input("enetr a anagram:")
b=input("enetr a anagram:")
flag=True
for i in a:
    count=0
    for k in a:
        if(i==k):
            count+=1
    counts=0
    for j in b:
        if(i==j):
            counts+=1
    if(count!=counts):
        flag=False

if(flag):
    print("they are anagram")
else:
    print("they are not anagram")