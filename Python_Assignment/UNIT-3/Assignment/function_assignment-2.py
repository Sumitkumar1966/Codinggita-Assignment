
# Part A — Output Guessing Questions

**Total: 20 Questions**

For every question:
- Read the code carefully.
- Write the exact output, including line breaks and spaces where relevant.
- If a function returns a value but does not print it, remember that the value will not appear automatically.

## Section 1 — Parameters, Arguments, and Basic Return Values

### Q1. Function Call with Two Arguments

Predict the output:

```python
def show_details(name, age):
    print("Name:", name)
    print("Age:", age)


show_details("Riya", 19)
show_details("Aman", 20)
```

*Hint: Check how each positional argument is assigned to its matching parameter.*

### Q2. Returning a Value

Predict the output:

```python
def calculate_sum(a, b):
    return a + b


answer = calculate_sum(12, 8)
print("Answer:", answer)
print(calculate_sum(5, 7))
```

*Hint: Trace the returned values and notice where each value is printed.*

### Q3. Return Does Not Mean Print

Predict the output:

```python
def multiply(a, b):
    result = a * b
    return result


multiply(4, 5)
print("Function completed")
```

*Hint: A returned value is not displayed unless it is printed or used.*

### Q4. Using a Returned Value in Another Calculation

Predict the output:

```python
def square(number):
    return number * number


result = square(5)
final_result = result + 10

print(result)
print(final_result)
```

*Hint: First calculate the returned square, then use that value in the next expression.*

### Q5. Returning Multiple Values

Predict the output:

```python
def calculate(number):
    return number + 5, number * 2


first, second = calculate(10)

print(first)
print(second)
print(first + second)
```

*Hint: Match the first returned value with the first variable and the second with the second.*

---

## Section 2 — Returning Values and Reusing Them

### Q6. Calling a Function More Than Once

Predict the output:

```python
def get_price(price, quantity):
    return price * quantity


bill_1 = get_price(50, 3)
bill_2 = get_price(20, 4)

print("Bill 1:", bill_1)
print("Bill 2:", bill_2)
print("Total:", bill_1 + bill_2)
```

*Hint: Calculate each function call separately, then add the stored results.*

### Q7. Function Call Inside Another Function Call

Predict the output:

```python
def add(a, b):
    return a + b


def double(number):
    return number * 2


answer = double(add(5, 3))
print(answer)
```

*Hint: Evaluate the inner function call before evaluating the outer function call.*

### Q8. Returning Two Calculated Values

Predict the output:

```python
def rectangle(length, breadth):
    area = length * breadth
    perimeter = 2 * (length + breadth)
    return area, perimeter


a, p = rectangle(6, 4)

print("Area:", a)
print("Perimeter:", p)
```

*Hint: Calculate area and perimeter separately, then match them with the returned variables.*

### Q9. Using the Same Returned Value Twice

Predict the output:

```python
def get_discount(price):
    return price * 10 / 100


discount = get_discount(500)
final_price = 500 - discount

print("Discount:", discount)
print("Final price:", final_price)
print("Double discount:", discount * 2)
```

*Hint: The returned discount is stored once and reused in both later calculations.*

### Q10. Difference Between Print and Return

Predict the output:

```python
def first_function(number):
    print(number * 2)


def second_function(number):
    return number * 2


result_1 = first_function(6)
result_2 = second_function(6)

print("First result:", result_1)
print("Second result:", result_2)
```

*Hint: Compare what each function displays with what each function returns.*

---
# =====================================================================================================================
  # Q1
def show_details(name, age):
    print("Name:", name)
    print("Age:", age)


show_details("Riya", 19)
show_details("Aman", 20)

output===>>>>
Name: Riya
Age: 19
Name: Aman
Age: 20

# Q2
def calculate_sum(a, b):
    return a + b


answer = calculate_sum(12, 8)
print("Answer:", answer)
print(calculate_sum(5, 7))
OUTPUT===>>>|

Answer: 20
12
# Q3
def multiply(a, b):
    result = a * b
    return result


multiply(4, 5)
print("Function completed")

OUTPUT:
Function completed
# Q4
def square(number):
    return number * number


result = square(5)
final_result = result + 10

print(result)
print(final_result)

#25
#35
# Q5

def calculate(number):
    return number + 5, number * 2


first, second = calculate(10)

print(first)
print(second)
print(first + second)

# 15
# 20
# 35

# Q6
def get_price(price, quantity):
    return price * quantity


bill_1 = get_price(50, 3)
bill_2 = get_price(20, 4)

print("Bill 1:", bill_1)
print("Bill 2:", bill_2)
print("Total:", bill_1 + bill_2)

# Bill 1: 150
# Bill 2: 80
# Total: 230


# Q7. Function Call Inside Another Function Call

def add(a, b):
    return a + b


def double(number):
    return number * 2


answer = double(add(5, 3))
print(answer)

# Output:
# 16


# Q8. Returning Two Calculated Values

def rectangle(length, breadth):
    area = length * breadth
    perimeter = 2 * (length + breadth)
    return area, perimeter


a, p = rectangle(6, 4)

print("Area:", a)
print("Perimeter:", p)

# Output:
# Area: 24
# Perimeter: 20


# Q9. Using the Same Returned Value Twice

def get_discount(price):
    return price * 10 / 100


discount = get_discount(500)
final_price = 500 - discount

print("Discount:", discount)
print("Final price:", final_price)
print("Double discount:", discount * 2)

# Output:
# Discount: 50.0
# Final price: 450.0
# Double discount: 100.0


# Q10. Difference Between Print and Return

def first_function(number):
    print(number * 2)


def second_function(number):
    return number * 2


result_1 = first_function(6)
result_2 = second_function(6)

print("First result:", result_1)
print("Second result:", result_2)

# Output:
# 12
# First result: None
# Second result: 12

# Q11. Using a Default Argument

def greet(name, message="Welcome"):
    print(message, name)


greet("Rohan")
greet("Meera", "Good Morning")

# Output:
# Welcome Rohan
# Good Morning Meera


# Q12. Default Value Is Used Only When an Argument Is Not Supplied

def calculate_bill(units, rate=5):
    return units * rate


print(calculate_bill(10))
print(calculate_bill(10, 8))
print(calculate_bill(5))

# Output:
# 50
# 80
# 25


# Q13. Multiple Default Parameters

def calculate_salary(basic, bonus=1000, deduction=500):
    return basic + bonus - deduction


print(calculate_salary(20000))
print(calculate_salary(20000, 3000))
print(calculate_salary(20000, 3000, 1000))

# Output:
# 20500
# 22500
# 22000


# Q14. Default Parameter and Returned Value

def calculate_total(price, quantity=2):
    total = price * quantity
    return total


amount = calculate_total(150)
print(amount)

amount = calculate_total(150, 4)
print(amount)

# Output:
# 300
# 600


# Q15. Default Parameters with a String

def make_message(name, course="Python", institute="ABC College"):
    return name + " is learning " + course + " at " + institute


print(make_message("Asha"))
print(make_message("Kabir", "Java"))
print(make_message("Neha", "C++", "XYZ Institute"))

# Output:
# Asha is learning Python at ABC College
# Kabir is learning Java at ABC College
# Neha is learning C++ at XYZ Institute


# Q16. Passing Arguments by Keyword

def student(name, age, course):
    print(name)
    print(age)
    print(course)


student(age=18, course="B.Tech", name="Arjun")

# Output:
# Arjun
# 18
# B.Tech


# Q17. Keyword Arguments in a Different Order

def calculate(a, b, c):
    return a + b * c


print(calculate(c=4, a=2, b=3))
print(calculate(b=5, c=2, a=10))

# Output:
# 14
# 20


# Q18. Keyword Arguments with Return Values

def calculate_amount(price, quantity, discount):
    total = price * quantity
    return total - discount


amount = calculate_amount(discount=50, quantity=3, price=200)
print("Payable amount:", amount)

# Output:
# Payable amount: 550


# Q19. Positional Arguments with a Default Parameter

def order(item, quantity=1, price=100):
    return quantity * price


print(order("Pen"))
print(order("Notebook", 3))
print(order("Bag", 2, 500))

# Output:
# 100
# 300
# 1000


# Q20. Positional and Keyword Arguments Together

def introduce(name, age, city):
    print(name, "is", age, "years old and lives in", city)


introduce("Rahul", city="Ahmedabad", age=19)

# Output:
# Rahul is 19 years old and lives in Ahmedabad

#Q21

def calculate_sum(a, b):
    return a + b

num_1 = int(input("Enter first number: "))
num_2 = input("Enter second number: ")

result = calculate_sum(num_1, num_2)
print("Sum:", result)

# Q22

def calculate_total(price, quantity):
    return price * quantity

total = calculate_total(50,4)
print("Total:", total)

# Q23
def calculate_square(number):
    return number * number

result = calculate_square(6)
print("Square:", result)

# Q24. Wrong Default Argument Placement

def calculate_price(price, quantity=1):
    return price * quantity


print(calculate_price(100))
print(calculate_price(100, 3))

# Output:
# 100
# 300


# Q25. Incorrect Keyword Argument Name

def calculate_total(price, quantity):
    return price * quantity


result = calculate_total(price=80, quantity=5)
print("Total:", result)

# Output:
# Total: 400


# Q26. Positional Argument After a Keyword Argument

def display_student(name, age, course):
    print("Name:", name)
    print("Age:", age)
    print("Course:", course)


display_student("Riya", 19, course="B.Tech")

# Output:
# Name: Riya
# Age: 19
# Course: B.Tech


# Q27. Incorrect Default Value Calculation

def calculate_bill(amount, tax=5):
    tax_amount = amount * tax / 100
    return amount + tax_amount


print("Bill:", calculate_bill(1000))

# Output:
# Bill: 1050.0


# Q28. Incorrect Order of Positional Arguments

def calculate_final_price(price, discount):
    discount_amount = price * discount / 100
    return price - discount_amount


price = 1000
discount = 10

result = calculate_final_price(price, discount)
print("Final price:", result)

# Output:
# Final price: 900.0


# Q29. Incorrectly Combining Default and Keyword Arguments

def calculate_delivery(amount, delivery_charge=40):
    return amount + delivery_charge


total = calculate_delivery(amount=500, delivery_charge=60)
print("Final amount:", total)

# Output:
# Final amount: 560


# Q30. Multiple Returned Values Assigned Incorrectly

def calculate_marks(mark_1, mark_2, mark_3):
    total = mark_1 + mark_2 + mark_3
    average = total / 3
    return total, average


total, average = calculate_marks(70, 80, 90)

print("Total:", total)
print("Average:", average)

# Output:
# Total: 240
# Average: 80.0

