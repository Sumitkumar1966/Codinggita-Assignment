# # Q1
# student_details = ["Aarav", 18, "B.Tech", 1]
# print(student_details)
# print(type(student_details))
# print(len(student_details))

# Q2

# languages = ["Python", "Java", "C", "C++", "JavaScript", "PHP"]
# print(languages[0])
# print(languages[2])
# print(languages[len(languages)-1])
# print(languages[len(languages)-2])
# print(languages[-4])

# Q3

# cities = ["Delhi", "Mumbai", "Pune", "Jaipur", "Surat", "Kolkata"]
# cities[1]="Ahmedabad"
# cities[5]="chennai"
# print(cities)

# Q4
# numbers = [10, 20, 30, 40, 50, 60, 70, 80]
# print(numbers[0:4])
# print(numbers[2:6])
# print(numbers[5:8])
# print(numbers[0:8:2])
# print(numbers[-1:-9:-1])

# Q5
# numbers = [8, 12, 16, 20, 24]
# for i in range(len(numbers)):
#     print(f'index {i}:{numbers[i]}')
# i=0
# while i<len(numbers):
#     print(f'index {i}:{numbers[i]}')
#     i+=1

# Q6
# marks = [78, 85, 92, 66, 89]
# sum=0
# for i in range(len(marks)):
#     sum+=marks[i]
# print("total marks:",sum)
# print("average marks:",sum/len(marks))

# Q7

# digits = [1, 2, 3, 4, 5, 6]
# reverse=0
# for i in range(-1,-7,-1):
#     reverse=reverse*10+digits[i]
# print(reverse)

# Q8

# numbers = [1, 2, 3, 4, 5, 6, 7, 8]
# for i in range(-1,-9,-1):
#     if numbers[i]%2==0:
#         print(numbers[i],end="")

# # Q9
# numbers = [10, -4, 0, 8, -2, 0, 5]
# count1=0
# count2=0
# count3=0
# for i in range(-1,-8,-1):
#     if numbers[i]>0:
#         count1+=1
#     elif numbers[i]==0:
#         count2+=1
#     else:
#         count3+=1
# print(f'Positive number: {count1}')
# print(f'zeros: {count2}')
# print(f'Negative numbers: {count3}')

# Q10

# numbers = [3, 8, 1, 6, 9, 4]
# even_list=[]
# odd_list=[]
# for i in range(0,6):
#     if numbers[i]%2==0:
#         even_list+=[numbers[i]]
#     else:
#         odd_list+=[numbers[i]]
# print("Even list:",even_list)
# print("Odd list:",odd_list)

# Q11
# numbers = [14, 5, 29, -3, 18, 10]
# largest=numbers[0]
# smallest=numbers[0]
# for i in range(len(numbers)):
#     if numbers[i]>largest:
#         largest=numbers[i]
#     if numbers[i]<smallest:
#         smallest=numbers[i]
# print(largest)
# print(smallest)

# Q12

# first =[1, 2, 2, 3]

# first1=[]
# for i in range(-1,-len(first)-1,-1):
#     first1+=[first[i]]
#     # second1+=[second1[i]]
# if first==first1:
#     print("palindrome")
# else:
#     print("not palindrome")


# Q13

# first = [10, 20, 30, 40]
# second = [10, 20, 30, 40]
# third = [10, 20, 40, 30]

# print("first == second:", first == second)
# print("first == third:", first == third)
# print("second == third:", second == third)

# Q14

# first = []
# second = []
# third = first

# print("first == second:", first == second)
# print("first is second:", first is second)

# print("first == third:", first == third)
# print("first is third:", first is third)

# Difference between == and is:
# - == (Equality Operator): Checks whether two variables have the same values.
# - is (Identity Operator): Checks whether two variables refer to the same object in memory.

# Q15

# numbers = [2, 4, 2, 5, 4, 6, 5, 7]
# new_list=[]
# for i in numbers:
#     if i not in new_list:
#         new_list+=[numbers[i]]
# print("original list:",numbers)
# print("list without duplicate:",new_list)


