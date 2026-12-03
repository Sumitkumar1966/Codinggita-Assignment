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



