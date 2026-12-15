# text = "python"

# # print("p" in text)   True 
# # print("P" in text)      False 
# # print("tho" in text)    True 
# # print("java" in text)     False 

# Q2

# numbers = [10, 20, 30, 40, 50]

# print(10 in numbers)
# print(25 in numbers)
# print(50 in numbers)
# print(10 not in numbers)
# True
# False
# True
# False

# Q3

# a = "Good"
# b = "Morning"

# print(a + b)
# print(a + " " + b) 
# GoodMorning
# Good Morning

# Q4

# first = [1, 2]
# second = [3, 4]

# result = first + second

# print(result)
# print(first)
# print(second)

# [1, 2, 3, 4]
# [1, 2]
# [3, 4]

# Q5

# numbers = []

# numbers.append(10)
# numbers.append(20)
# numbers.append(30)

# print(numbers)
# print(len(numbers))

# [10, 20, 30]
# 3

# Q6

# details = []

# details.append("Aarav")
# details.append(18)
# details.append(True)
# details.append(75.5)

# print(details)
# print(type(details[1]))
# print(type(details[2]))

# ['Aarav', 18, True, 75.5]
# <class 'int'>
# <class 'bool'>

# Q7

# a = 10
# b = a

# b += 1

# print(a)
# print(b)

# 10
# 11

# Q8

# first = [1, 2, 3]
# second = first

# second += [4]

# print(first)
# print(second)
# print(first is second)

# Q9 


# first = [5, 10, 15]
# second = first

# second.append(20)

# print(first)
# print(second)
# print(id(first) == id(second))

# [5, 10, 15, 20]
# [5, 10, 15, 20]
# True

# # Q10

# first = [1, 2, 3]
# second = first.copy()

# second.append(4)

# print(first)
# print(second)
# print(first is second)
# print(first == second)

# [1, 2, 3]
# [1, 2, 3, 4]
# False
# False

# Q11

# first = ["red", "green", "blue"]
# second = first.copy()

# print(first == second)
# print(first is second)
# print(id(first) == id(second))
# True
# False
# False

# Q12
# numbers = [10, 30, 40]

# numbers.insert(1, 20)
# numbers.insert(0, 5)

# print(numbers)
# [5, 10, 20, 30, 40]

# Q13
# numbers = [0, 1]

# numbers.insert(5, 2)

# print(numbers)
# print(numbers[2])
# print(len(numbers))

# [0, 1, 2]
# 2
# 3

# Q14

# first = [1, 2]
# second = [3, 4]

# first.extend(second)

# print(first)
# print(second)
# [1, 2, 3, 4]
# [3, 4]

# Q15

# numbers = []

# numbers.extend([1, 2])
# numbers.extend([[3, 4]])

# print(numbers)
# print(len(numbers))
# print(numbers[2])

# [1, 2, [3, 4]]
# 3
# [3, 4]

# Q16

# numbers = [10, 20, 30, 40]

# removed = numbers.pop()

# print(numbers)
# print(removed)

# [10, 20, 30]
# 40

# Q17

# numbers = [10, 20, 30, 40, 50]

# removed = numbers.pop(1)

# print(numbers)
# print(removed)

# Q18

# numbers = [1, 2, 2, 3, 2, 4]
# numbers.remove(2)
# print(numbers)
# print(numbers.count(2))
# [1, 2, 3, 2, 4]
# 2

# Q19
# numbers = [10, 20, 30, 40, 50]
# del numbers[1]
# print(numbers)

# [10, 30, 40, 50]

# Q20

# numbers = [10, 20, 30, 40, 50, 60]
# del numbers[1:4]
# print(numbers)

# [10, 50, 60]

# Q21

# numbers = [1, 2, 3, 4]
# numbers.clear()
# print(numbers)
# print(len(numbers))
# []
# 0

# Q22

# numbers = [10, 20, 30, 20, 40]
# print(numbers.index(20))
# print(numbers.index(40))
# 1
# 4

# Q23

# numbers = [1, 2, 3, 3, 3, 4, 4, 5]

# print(numbers.count(3))
# print(numbers.count(4))
# print(numbers.count(7))
# 3
# 2
# 0

# Q24

# numbers = [20, 10, 5, 10, 13, 34]

# numbers.sort()

# print(numbers)

# words = ["ball", "apple", "cat"]
# words.sort()

# print(words)
# [5, 10, 10, 13, 20, 34]
# ['apple', 'ball', 'cat']

# Q25

# first = [5, 2, 8, 1]

# first.sort()
# print(first)

# first.reverse()
# print(first)

# second = [5, 2, 8, 1]
# second.reverse()
# print(second)

# [1, 2, 5, 8]
# [8, 5, 2, 1]
# [1, 8, 2, 5]

# Q26

# name=input("Enter a word:")
# ch=input("Enter your ch:")
# if ch in name:
#     print(f'{ch} is present in word')
# else:
#     print(f'{ch} is not present in word')

# Q27

# numbers = [12, 25, 38, 45, 50, 63]
# n=4
# if n in numbers:
#     print(f'{n} is present in word')
# else:
#     print(f'{n} is not present in word')

# Q28

# first=input("Enter first name:")
# second=input("Enter Srcond name:")
# print("full name:",first+" "+second)

# Q29
# first = [10, 20, 30]
# second = [40, 50, 60]
# combined=first+second
# print(combined)

# Q30
# list1=[]
# a=int(input("How many numbers do you want to enter?"))
# for i in range(a):
#     n=input(f'Enter {i}-number:')
#     list1+=n
# print(list1)

# Q31 
# list1=[]
# a=int(input("How many numbers do you want to enter?"))
# for i in range(a):
#     name=input(f'Enter {i}-number:')
#     list1+=name
# print(list1)

# Q32 
# list1=[]
# evenlist=[]
# a=int(input("how many no.:"))
# for i in range(a):
#     n=int(input(f'Enter number {i}:'))
#     list1.append(n)
# print(list1)
# for n in list1:
#     if n%2==0:
#         evenlist.append(n)
# print(list1)
# print(evenlist)

# Q33
# first = [10, 20, 30]
# second = first
# second.append(40)
# print(first)
# print(second)
# print(first is second)

# [10, 20, 30, 40]
# [10, 20, 30, 40]
# True

# Q34
# original = [2, 4, 6, 8]
# copy=original.copy()
# copy.append(10)
# print(original)
# print(copy)
# print(original is copy)

# [2, 4, 6, 8]
# [2, 4, 6, 8, 10]
# False

# Q35
# original = [[1, 2], [3, 4]]
# copied = original.copy()

# # 1. Add 5 to the first inner list through copied
# copied[0].append(5)

# # 2. Replace the second inner list
# copied[1] = [7, 8]

# # 3. Display both lists
# print("Original:", original)
# print("Copied:", copied)

# Original: [[1, 2, 5], [3, 4]]
# Copied: [[1, 2, 5], [7, 8]]

# Q36

# numbers = [10, 20, 40, 50]

# numbers.insert(2, 30)

# print(numbers)

# Q37

# names = ["Riya", "Aman", "Karan"]
# name=input("enter your name:")
# names.insert(0,name)
# print(names)
# Q38
# morning_batch = ["Aarav", "Riya", "Kabir"]
# evening_batch = ["Meera", "Dev"]
# morning_batch.extend(evening_batch)
# print(morning_batch)
# print(evening_batch)

# Q39
# numbers = []

# numbers.extend([10, 20])
# numbers.extend([30, 40, 50])

# print("Final list:", numbers)
# print("Length:", len(numbers))

# Q40

# numbers = [10, 20, 30, 40, 50]

# removed = numbers.pop()

# print("Updated list:", numbers)
# print("Removed value:", removed)

# Q41 
# numbers = [5, 10, 15, 20, 25, 30]

# index = int(input("Enter index to remove: "))

# removed = numbers.pop(index)

# print("Removed value:", removed)
# print("Updated list:", numbers)

# Q42 
# numbers = [10, 20, 30, 20, 40, 20]

# num = int(input("Enter value to remove: "))

# numbers.remove(num)

# print("Updated list:", numbers)

# Q43 

# numbers = [10, 20, 30, 40, 50, 60, 70]
# del numbers[1]
# del numbers[2:4]
# print("Final list:", numbers)

# Q44
# subjects = ["Python", "Maths", "English", "Physics"]

# subjects.clear()

# print("Subjects:", subjects)
# print("Length:", len(subjects))

# Q45

# numbers = [12, 25, 18, 25, 30, 25]

# num = int(input("Enter number to search: "))

# index = numbers.index(num)

# print("First occurrence index:", index)

# Q46
# numbers = [2, 4, 2, 6, 2, 8, 4, 10]
# num = int(input("Enter number: "))
# count = numbers.count(num)
# print(f"{num} occurs {count} times.")

# Q47

# numbers = [45, 12, 78, 23, 9, 56]

# numbers.sort()
# print("Ascending order:", numbers)
# y=numbers
# y.reverse()
# print("Descending order:",y)

# Q48

# names = ["Rohan", "Aman", "Meera", "Karan", "Asha"]

# names.sort()

# print("Sorted names:", names)

# Q49

# numbers = [10, 30, 20, 50, 40]

# print("Before reverse:", numbers)

# numbers.reverse()

# print("After reverse:", numbers)

# Q50
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print("first element:",matrix[0][0])
matrix[0][0]=10
print(matrix)
for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        print(matrix[i][j])
