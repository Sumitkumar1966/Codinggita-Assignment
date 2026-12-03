def show(n):
    if n == 0:
        print("Stop")
        return

    print(n)
    show(n - 1)
    print(n)

show(2)

2
1
Stop
1
2

# Q2
it stops because return exceutes the current function call
def total(n):
    if n == 0:
        return 0

    return n + total(n - 1)
# Q3

def count(n):
    if n == 0:
        return

    count(n + 1)

as count(n+1) is moving away from zero so it never meet the basse case so corre ct code would be 
def count(n):
    if n == 0:
        return

    return count(n - 1)
# Q4

def answer(n):
    if n == 0:
        return 0

    n + answer(n - 1)

print(answer(3))

it give typeError 
becaue we  are adding no. to none value type
# Q5

def countdown(n):
    if n==0:
        return "Done!"
    print(n)
    return countdown(n-1)
print(countdown(0))

# Q6

#  Q 6
# def countdown(n):
#     if n==0:
#         return "Done!"
#     countdown(n-1)
#     print(n)
    
    
# countdown(4)

# Q7
# sum=0
# def sumu(n):
#     if n==0:
#         return
#     global sum
#     sum+=n
#     return sumu(n-1)

# sumu(5)
# print(sum)

# Q8

# fact=1
# def fac(n):
#     if n==0:
#         return
    
#     global fact
#     fact*=n
#     return fac(n-1)
# fac(4)
# print(fact)

# Q9

# n=3456
# sum=0
# def digit(n):
#     if n==0:
#         return
#     global sum
#     digit_1=n%10
#     sum+=digit_1
#     return digit(n//10)
# digit(3456)
# print(sum)

# Q10

# result=1
# def power(a,b):
#     if b==0:
#         return 1
#     global result
#     result*=2
#     return power(a,b-1)
# print(power(2,5))
# # print(result)


# method-2

# def power(a,b):
#     if b==0:
#         return 1
#     return a*power(a,b-1)
# print(power(2,5))


# Q11
# countt=0
# def count(n):
#     if n==0:
#         return 1
#     global countt
#     digit=n%10
#     countt+=1
#     return count(n//10)
# count(3456)
# print(countt)

# m-2
# def count(n):
#     if n==0:
#         return 0
#     return 1+count(n//10)
# print(count(3465))

# Q12

# def reverse(string):
#     if 



# def reverse_text(text):
#     if len(text) <= 1:
#         return text

#     return text[-1] + reverse_text(text[:-1])


# print(reverse_text("cat"))
# print(reverse_text("a"))
# print(reverse_text(""))

# Q13

# def feb(n):
#     if n==0:
#         return 0
#     if n==1:
#         return 1
#     return feb(n-1)+feb(n-2)
# print(feb(5)) 

# Q14
# largest=0
# def max_digit(n):
#     if n==0:
#         return 0
#     global largest
#     digit=n%10
#     if digit>=largest:
#         largest=digit
    
#     return max_digit(n//10)
# max_digit(73284)
# print(largest)

# Q 15

# def mystery(n):
#     if n <= 1:
#         return n

#     return mystery(n - 1) + mystery(n - 2)
# print(mystery(4))  ## 3
# print(mystery(2)) ## 1
# print(mystery(0)) ## 0

# Q16

# def factorial(n):
#     if n == 0:
#         return 1

#     return n * factorial(n - 1)
# print(factorial(0))

# Q17

# def stop_at_zero(n):
#     print(n)
#     if n == 0:
#         return 0
#     return stop_at_zero(n-1)

# stop_at_zero(4)

# Q18
Loops are generally better for very large counting tasks
 because they are more memory-efficient than recursion.



