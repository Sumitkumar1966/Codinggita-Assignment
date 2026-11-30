# Q1
def show_number():
    number = 5
    number = number + 1
    print(number)

show_number()
show_number()

// output:
6
6
# Q2

# Q1. Local Variable in a Function
def show_number():
    number = 5
    number = number + 1
    print(number)

show_number()
show_number()

# Output:
# 6
# 6


# Q2. Local and Global Variables with the Same Name
number = 100

def show_number():
    number = 50
    print("Inside:", number)

show_number()
print("Outside:", number)

# Output:
# Inside: 50
# Outside: 100


# Q3. Reading a Global Variable
college = "ABC College"

def display():
    print("Welcome to", college)

display()
print(college)

# Output:
# Welcome to ABC College
# ABC College


# Q4. Reading a Global Variable Before Assigning the Same Name Locally
x = 10

def demo():
    print(x)
    x = 20

demo()

# Error: UnboundLocalError
# Python treats x as a local variable because it is assigned
# inside the function. print(x) tries to access that local
# variable before it has been assigned a value.


# Q5. Using a Different Local Variable Name
x = 10

def demo():
    print(x)
    local_x = 20
    print(local_x)

demo()
print(x)

# Output:
# 10
# 20
# 10


# Q6. Updating a Global Variable
score = 15

def update_score():
    global score
    score = score + 5
    print("Inside:", score)

update_score()
print("Outside:", score)

# Output:
# Inside: 20
# Outside: 20


# Q7. Local Variables in Different Functions
def first():
    value = 10
    print(value)

def second():
    value = 25
    print(value)

first()
second()
first()

# Output:
# 10
# 25
# 10


# Q8. Variable Created Inside an if Block
if True:
    message = "Python is easy"

print(message)

# Output:
# Python is easy


# Q9. Variable Created Inside a for Loop
for number in range(4):
    pass

print(number)

# Output:
# 3


# Q10. An Existing Variable Used by a for Loop
number = 100

for number in range(2, 5):
    pass

print(number)

# Output:
# 4


# Q11. A Loop That Does Not Execute
for count in range(0):
    pass

print(count)

# Error: NameError
# The loop does not execute even once, so count is never
# assigned a value.


# Q12. Variable Created Inside a while Loop
count = 1

while count <= 4:
    last_value = count * 2
    count += 1

print(last_value)

# Output:
# 8


# Q13. A while Loop That Does Not Execute
count = 5

while count < 5:
    result = count * 10

print(result)

# Error: NameError
# The condition is False from the beginning, so the loop
# never executes and result is never created.


# Q14. Loop Variable Inside a Function
def calculate():
    for number in range(3):
        pass

    print(number)

calculate()

# Output:
# 2


# Q15. Accessing a Function's Local Variable Outside the Function
def calculate():
    result = 25
    print(result)

calculate()
print(result)

# Output:
# 25

# Error: NameError
# result is a local variable of calculate().
# It cannot be accessed outside the function.


# Q16. Nested Function and Enclosing Scope
def outer():
    number = 40

    def inner():
        print(number)

    inner()

outer()

# Output:
# 40


# Q17. Local, Enclosing, and Global Variables
value = 100

def outer():
    value = 50

    def inner():
        value = 20
        print("Inner:", value)

    inner()
    print("Outer:", value)

outer()
print("Global:", value)

# Output:
# Inner: 20
# Outer: 50
# Global: 100


# Q18. Updating an Enclosing Variable with nonlocal
def outer():
    count = 5

    def inner():
        nonlocal count
        count = count + 3
        print("Inner:", count)

    inner()
    print("Outer:", count)

outer()

# Output:
# Inner: 8
# Outer: 8
