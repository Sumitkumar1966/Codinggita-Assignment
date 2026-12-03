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

# Q19. Personal Greeting Function

def greet_student():
    student_name = "Rahul"
    print("Welcome to Python,", student_name+"!")

greet_student()
greet_student()

# Q20

def add(a, b):
    print("Addition:", a+b)

def subtract(a, b):
    print("Subtraction:", a-b)

def multiply(a, b):
    print("Multiplication:", a*b)

def divide(a, b):
    print("Division:", a/b)

add(10, 5)
subtract(10, 5)
multiply(10, 5)
divide(10, 5)

# Q21

def display_result(name, marks):
    percentage = marks/100*100
    print("Name:", name)
    print("Marks:", marks)
    print("Percentage:", percentage, "%")

display_result("Rahul", 85)
display_result("Priya", 92)
display_result("Aman", 78)


# Q22. Counter Using a Global Variable

visitor_count = 0

def record_visit():
    global visitor_count
    visitor_count += 1
    print("Visitors:", visitor_count)

record_visit()
record_visit()
record_visit()
record_visit()
record_visit()

print("Total visitors:", visitor_count)
# Q23
total_amount=0
def add_items(price):
  global total_amount
  total_amount+=price
  print(total_amount)
add_items(50)
add_items(100)
add_items(150)
add_items(200)

# Q24

def celsius_to_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    print("Fahrenheit:", fahrenheit)


def fahrenheit_to_celsius(fahrenheit):
    celsius = (fahrenheit - 32) * 5/9
    print("Celsius:", celsius)


# Calling both functions multiple times
celsius_to_fahrenheit(0)
celsius_to_fahrenheit(100)
celsius_to_fahrenheit(25)

fahrenheit_to_celsius(32)
fahrenheit_to_celsius(212)
fahrenheit_to_celsius(98.6)

# Q25
def find_largest(a, b, c):
    if a > b and a > c:
        largest = a
    elif b > a and b > c:
        largest = b
    else:
        largest = c

    print("Largest:", largest)

find_largest(10, 20, 30)
find_largest(50, 25, 40)
find_largest(7, 15, 9)

# Q26

def calculate_salary(basic_salary):
    hra = basic_salary * 20 / 100
    travel_allowance = basic_salary * 10 / 100
    gross_salary = basic_salary + hra + travel_allowance

    print("Basic Salary:", basic_salary)
    print("HRA:", hra)
    print("Travel Allowance:", travel_allowance)
    print("Gross Salary:", gross_salary)
    print("--------------------")

calculate_salary(20000)
calculate_salary(30000)
calculate_salary(40000)

# Q27

attempt_count = 0

def record_attempt():
    global attempt_count
    attempt_count = attempt_count + 1
    print("Attempt:", attempt_count)

record_attempt()
record_attempt()
record_attempt()
record_attempt()

print("Final Attempt Count:", attempt_count)
# Q28

def login_system():
    correct_username = "Sumit"
    correct_password = "12345"

    def check_credentials(username, password):
        if username == correct_username and password == correct_password:
            print("Login successful")
        else:
            print("Invalid username or password")

    check_credentials("Sumit", "12345")
    check_credentials("Rahul", "12345")
    check_credentials("Sumit", "67890")


login_system()

# Q29

def bank_account():
    balance=3000
    def show_balance():
        print("currwnt balance:",balance)
    show_balance()
    balance+=3000
    show_balance()
bank_account()

# Q30

def bank_account():
    initial_balance=5000
    def deposit(amount):
        nonlocal initial_balance
        print(" initial balnce:",initial_balance)
        
        initial_balance+=amount
        print("balance:",initial_balance)
    def withdraw(amount):
        nonlocal initial_balance
        print("initial_balance:",initial_balance)
        
        if amount<=initial_balance:
            initial_balance-=amount
            print("balance:",initial_balance)
        else:
            print("insufficent balance")
    deposit(4000)
    withdraw(8000)
    withdraw(2000)
bank_account()

# Q31

def analyze_student(name, m1, m2, m3):

    def calculate_total():
        total = m1 + m2 + m3
        print("Total Marks:", total)
        return total

    def calculate_average():
        average = calculate_total() / 3
        print("Average Marks:", average)
        return average

    def display_report():
        total = m1 + m2 + m3
        average = total / 3

        print("\nStudent Name:", name)
        print("Total Marks:", total)
        print("Average Marks:", average)

    calculate_total()
    calculate_average()
    display_report()


analyze_student("Rahul", 85, 90, 80)
analyze_student("Priya", 75, 88, 92)

# Q32


def digital_wallet():

    balance = 5000

    def add_money(amount):
        nonlocal balance
        balance = balance + amount
        print("\nMoney Added:", amount)
        show_balance()

    def spend_money(amount):
        nonlocal balance

        if amount <= balance:
            balance = balance - amount
            print("\nMoney Spent:", amount)
        else:
            print("\nInsufficient Balance!")

        show_balance()

    def show_balance():
        print("Current Balance:", balance)

    show_balance()

    add_money(1000)
    add_money(500)

    spend_money(2000)
    spend_money(1000)


digital_wallet()


# Q33
def electricity_bill(name, unit):
    total = 0
    surcharge = 0
    final_bill = 0

    def calculate_charge():
        nonlocal total
        if unit <= 100:
            total = unit * 2
        elif unit <= 200:
            total = unit * 3
        else:
            total = unit * 5

    def calculate_surcharge():
        nonlocal surcharge, final_bill
        surcharge = 0.05 * total
        final_bill = surcharge + total

    def display_bill():
        print("name:", name)
        print("Units:", unit)
        print("electricity_bill:", total)
        print("surcharge:", surcharge)
        print("final bill:", final_bill)

    calculate_charge()
    calculate_surcharge()
    display_bill()


electricity_bill("Sumit", 10)


# Q34
def place_order(name,a,b,c):
    subtotal=0
    dicount=0
    def calculate_subtotal():
        nonlocal subtotal
        subtotal=a+b+c
    def apply_discount():
        nonlocal dicount,subtotal
        if subtotal>=1000:
            dicount=0.1*subtotal
    def print_invoice():
        nonlocal subtotal,dicount
        print("Nmae:",name)
        print("subtotal:",subtotal)
        print("dicount:",dicount)
        print("Final Amount:",subtotal-dicount)
    
    calculate_subtotal()
    apply_discount()
    print_invoice()
place_order("Sumit",400,500,400)
`
# Q35

def attendance_tracker(name,total_classes,attended_classes):
    att_pert=0
    def mark_attendence():
        nonlocal attended_classes
        attended_classes+=1
    def calculate_percentage():
        nonlocal total_classes,attended_classes,att_pert
        att_pert=(attended_classes/total_classes)*100
    def display_status():
        nonlocal att_pert,attended_classes
        print("name:",name)
        print("attended_classes:",attended_classes)
        print("total_classes:",total_classes)
        print("attendance_percentage:",att_pert,"%")
        if att_pert>=75:
            print("Eligible")
        else:
            print("not eligible")
    mark_attendence()
    calculate_percentage()
    display_status()
attendance_tracker("Sumit",300,280)




