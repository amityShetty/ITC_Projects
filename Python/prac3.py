# Python Fundamentals
# Due: 2026-11-30

# Q1. Variables and Data Types
# Create variables to store the following information about a product and print each with its type:
# • Product name (string)
# • Price (float)
# • Quantity in stock (integer)
# • Is available (boolean)
# Then calculate and print the total inventory value (price × quantity) with the message: "Total inventory value: $X.XX"

from datetime import date, timedelta
from statistics import mean
import math
import random
import json
import csv

product_name="Television"
price=15000.00
quantity=20
inStock=True

print(type(product_name))
print(type(price))
print(type(quantity))
print(type(inStock))

print(f"Total inventory value: ${price*quantity:.2f}")

# Q2. String Operations
# Given the string sentence = "python programming is fun and powerful":
# a) Convert it to title case and print it 
# b) Count how many times the letter "p" appears (case-insensitive) 
# c) Replace "fun" with "exciting" and print the result 
# d) Extract and print the word "programming" using slicing 
# e) Check if the sentence starts with "python" and ends with "powerful" — print both results

str="python programming is fun and powerful"
print(str.title())

count=0
for s in str:
    if s=='p'or s=='P':
        count+=1
print(f"the letter \"p\" appears {count} times")

val=str.replace("fun","exciting")
print(val)

print(str[7:18])

print("\nsentence starts with \"python\" and ends with \"powerful\"")
if str.startswith("python") and str.endswith("powerful"):
    print("yes")
else:
    print("no")

# Q3. Conditionals
# Write a program that takes a student's percentage score and prints their grade:
# • 90–100: "Grade: A+ (Outstanding)"
# • 80–89: "Grade: A (Excellent)"
# • 70–79: "Grade: B (Good)"
# • 60–69: "Grade: C (Average)"
# • 50–59: "Grade: D (Below Average)"
# • Below 50: "Grade: F (Fail)"
# Also print "Pass" or "Fail" based on whether the score is 50 or above. 
# Test with scores: 95, 73, 45.

score=73
print(f"\nscore is {score}")
match score:
    case x if x in range(90, 101):
        print("Grade: A+ (Outstanding)")
    case x if x in range(80,90):
        print("Grade: A (Excellent)")
    case x if x in range(70,80):
        print("Grade: B (Good)")
    case x if x in range(60,70):
        print("Grade: C (Average)")
    case x if x in range(50,60):
        print("Grade: D (Below Average)")
    case x if x in range(0,50):
        print("Grade: F (Fail)")
    case _:
        print("Invalid score")



# Q4. Loops
# a) Write a for loop that prints the multiplication table of 7 (from 7×1 to 7×10) in the format: "7 x 3 = 21"
# b) Using a while loop, find and print the sum of all numbers from 1 to 100 that are divisible by both 3 and 5.
# c) Write a nested loop that prints this pattern:
# *
# **
# ***
# ****
# *****
print("\ntable of 7 is:")
for i in range(1,11):
    print(f"7*{i}={7*i}")

i=1
tot=0
while i<=100:
    if i%3==0 and i%5==0:
        tot+=i
    i+=1
print("\ntotal of numbers divisible by 3 and 5 are: ",tot)
s=""
for i in range(1,6):
    for j in range(1,i+1):
        s+="*"
    print(s)
    s=""

# Q5. Basic Functions
# a) Write a function calculate_bmi(weight_kg, height_m) that returns the BMI (weight / height²) rounded to 1 decimal place. 
# It should also return a category: "Underweight" (below 18.5), "Normal" (18.5-24.9), 
# "Overweight" (25-29.9), or "Obese" (30+). Return both as a tuple.
# Test with: (70, 1.75) and (95, 1.68)

# b) Write a function is_prime(n) that returns True if n is a prime number and False otherwise. 
# Use it to print all prime numbers between 1 and 50.


def calculate_bmi(weight_kg,height_mtrs):

    bmi=round(weight_kg/(height_mtrs*height_mtrs),1)
    category=""

    if bmi<18.5:
        category="Underweight"
    elif bmi>18.5 and bmi<24.9:
        category="Normal"
    elif bmi>25 and bmi<29.9:
        category="Overweight"
    else:
        category="Obese"
    
    return (bmi,category)

print(calculate_bmi(60, 1.68))


def is_prime(n):
    if n < 2:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


for n in range(1, 51):
    if is_prime(n):
        print(n, end=" ")


# Q6. Advanced Functions
# a) Write a function create_profile(**kwargs) that accepts any keyword arguments and returns a formatted string. 
# If name is not provided, default it to "Anonymous". Print each key-value pair on a new line.
# Test with: create_profile(name="Alice", age=30, city="London", role="Developer")
# b) Using lambda and sorted(), sort this list of tuples by the second element (score) in descending order:

# c) Write a function apply_operations(number, *operations) that takes a number and any number of 
# functions as arguments, applies each function in sequence, and returns the final result.
# Test with:
# double = lambda x: x * 2
# add_ten = lambda x: x + 10
# square = lambda x: x ** 2
# result = apply_operations(5, double, add_ten, square)  # ((5*2)+10)^2 = 400


def create_profile(**kwargs):

    kwargs.setdefault("name", "Anonymous")

    result = []

    for key, value in kwargs.items():
        result.append(f"{key}: {value}")

    return "\n".join(result)

print(create_profile(name="Alice", age=30,city="London", role="Developer"))

students = [("Alice", 88), ("Bob", 95), ("Charlie", 72), ("Diana", 91)]

print(sorted(students,key=lambda stu:stu[1]))

def apply_operations(number, *operations):
    for operation in operations:
        number=operation(number)
    return number

def double(num):
    return num*2
def add_ten(num):
    return num+10
def square(num):
    return num**2

print(apply_operations(5, double, add_ten,square))

# Q7. Scope and Closures
# Write a function make_counter(start=0) that returns two inner functions: increment() and get_count(). 
# Each call to increment() should increase the counter by 1 and get_count() should return the current value. 
# Demonstrate that two separate counters maintain independent state.
# # Expected behaviour:
# counter_a = make_counter()
# counter_b = make_counter(10)
# counter_a["increment"]()
# counter_a["increment"]()
# counter_b["increment"]()
# print(counter_a["get_count"]())  # 2
# print(counter_b["get_count"]())  # 11

def make_counter(start=0):
  
    def increment():
        nonlocal start
        start+=1

    def get_count():
        return start
    
    return {"increment":increment,"get_count":get_count}

counter_a = make_counter()
counter_b = make_counter(10)
counter_a["increment"]()
counter_a["increment"]()
counter_b["increment"]()
print(counter_a["get_count"]())
print(counter_b["get_count"]())


# Q8. Lists and Tuples
# a) Given the list below, perform the following operations and print the result of each:
# numbers = [15, 8, 23, 4, 42, 16, 7, 35, 19, 11]
# • Sort the list in descending order without modifying the original (use sorted())
# • Find the second largest and second smallest numbers
# • Extract all even numbers using a list comprehension
# • Create a new list where each number is replaced by "even" or "odd"

numbers = [15, 8, 23, 4, 42, 16, 7, 35, 19, 11]
num=sorted(numbers,reverse=True)
print(num)
print(f"second largest: {num[1]},\nsecond smallest is: {num[-2]}")

print([n for n in numbers if n%2==0])

print(["even" if n%2==0 else "odd" for n in numbers])

# b) Write a function analyse_scores(scores) that takes a list of tuples (name, score) and returns a dictionary with keys: "highest" (name, score), 
# "lowest" (name, score), and "average" (float, rounded to 1 decimal).
# Test with:
# scores = [("Alice", 88), ("Bob", 72), ("Charlie", 95), ("Diana", 64), ("Eve", 81)]


# c) Using tuple unpacking and a list comprehension, swap the first and last elements of each inner tuple and filter out any tuple where the sum of elements is less than 10:
# pairs = [(3, 8), (1, 2), (7, 5), (4, 9), (2, 1)]
# Expected: [(8, 3), (5, 7), (9, 4)]  — (1,2) and (2,1) removed (sum < 10)

def analyse_scores(scores):
    scores.sort(key=(lambda score:score[1]))
    avg=mean(score for name,score in scores)

    return {
        "highest":f"{scores[-1]}",
        "lowest":f"{scores[0]}",
        "average":f"{avg:.2f}"
    }
    

scores = [("Alice", 88), ("Bob", 72), ("Charlie", 95), ("Diana", 64), ("Eve", 81)]
res=analyse_scores(scores)
print(f"the highest: {res["highest"]}")
print(f"the lowest: {res["lowest"]}")
print(f"the average: {res["average"]}")



pairs = [(3, 8), (1, 2), (7, 5), (4, 9), (2, 1)]
num=[]
for n1,n2 in pairs:
    if n1+n2>=10:
        num.append((n2,n1))

print(num)


# Q9. Dictionaries and Sets
# a) You have a list of orders. Write code to produce a summary dictionary that shows, for each product: total quantity sold, total revenue, and number of orders.
# orders = [
#     {"product": "Laptop", "qty": 2, "price": 999.99},
#     {"product": "Mouse", "qty": 5, "price": 29.99},
#     {"product": "Laptop", "qty": 1, "price": 999.99},
#     {"product": "Keyboard", "qty": 3, "price": 79.99},
#     {"product": "Mouse", "qty": 2, "price": 29.99},
#     {"product": "Monitor", "qty": 1, "price": 449.99},
#     {"product": "Keyboard", "qty": 1, "price": 79.99}
# ]

orders = [
    {"product": "Laptop", "qty": 2, "price": 999.99},
    {"product": "Mouse", "qty": 5, "price": 29.99},
    {"product": "Laptop", "qty": 1, "price": 999.99},
    {"product": "Keyboard", "qty": 3, "price": 79.99},
    {"product": "Mouse", "qty": 2, "price": 29.99},
    {"product": "Monitor", "qty": 1, "price": 449.99},
    {"product": "Keyboard", "qty": 1, "price": 79.99}
]
products={}

for order in orders:
    if order["product"] not in products:
        products[order["product"]]={"total_quantity":order["qty"],"total_revenue":order["price"]*order["qty"],"total_orders":1}
    else:
        products[order["product"]]["total_quantity"]+=order["qty"]
        products[order["product"]]["total_revenue"]=round(products[order["product"]]["total_quantity"]*order["price"],2)
        products[order["product"]]["total_orders"]+=1
    
print(products)

# b) Two teams submitted their project preferences. Using set operations, find:
# team_a = {"API Design", "Database", "ML Model", "Dashboard", "Auth System"}
# team_b = {"Dashboard", "Mobile App", "API Design", "Chatbot", "Auth System"}
# • Projects both teams want (intersection)
# • Projects unique to each team (difference)
# • All distinct projects mentioned (union)
# • Projects wanted by exactly one team (symmetric difference)

team_a = {"API Design", "Database", "ML Model", "Dashboard", "Auth System"}
team_b = {"Dashboard", "Mobile App", "API Design", "Chatbot", "Auth System"}

print(team_a.intersection(team_b))
print(team_a-team_b)
print(team_b-team_a)
print(team_a.union(team_b))
print(team_a.symmetric_difference(team_b))

# Q10. Modules and Imports
# a) Using the math and random modules, write code that:
# • Generates a list of 10 random floats between 1.0 and 100.0 (use random.uniform)
# • Prints the ceiling and floor of each number
# • Prints the mean (sum/count) rounded to 2 decimal places

nums=[random.uniform(1.0,100.0) for n in range(10)]
print(nums)
for n in nums:
    print(math.ceil(n),math.floor(n))
avg=sum(nums)/len(nums)
print(f"{avg:.2f}")

# b) Using the datetime module:
# • Print today's date in the format "30 November 2026"
# • Calculate and print how many days are left until New Year's Day 2027
# • Create a list of the next 5 Mondays from today and print each in "DD/MM/YYYY" format

today=date.today()
print(today)
print(today.strftime("%d %B %Y"))

new_year=date(2027,1,1)
days_left=new_year-date.today()
print(days_left)

#Monday - 0 Tuesday - 1 Wednesday - 2.. 
days_until_monday = (0 - today.weekday()) % 7
if days_until_monday == 0:
    days_until_monday = 7

next_monday = today + timedelta(days=days_until_monday)

mondays = [next_monday + timedelta(weeks=i) for i in range(5)]

for monday in mondays:
    print(monday.strftime("%d/%m/%Y"))

# Q11. Error Handling
# Write a function safe_calculator(expression_str) that takes a string like "10 + 5" or "20 / 0" and:
# • Splits the string into number, operator, number
# • Supports +, -, *, /, //, %, **
# • Handles ValueError, ZeroDivisionError, and unsupported operators with specific messages
# • Uses else to print the result only on success
# • Uses finally to print "Calculation attempted."
# Test with: "10 + 5", "20 / 0", "abc * 2", "8 ^ 3"

def safe_calculator(expression_str="10+5"):
    try:
        res=0

        operators = ["**", "//", "+", "-", "*", "/", "%"]

        for op in operators:
            if op in expression_str:
                num1, num2 = expression_str.split(op, 1)
                
                num1=float(num1.strip())
                num2=float(num2.strip())

                if op=="+":
                    res=num1+num2
                elif op=="-":
                    res=num1-num2
                elif op=="*":
                    res=num1*num2
                elif op=="/":
                    res=num1/num2
                elif op=="//":
                    res=num1//num2
                elif op=="**":
                    res=num1**num2
                elif op=="%":
                    res=num1%num2
                break
        else:
            raise ValueError("Unsupported operator")
    except ValueError as e:
        print(f"{e}")
    except ZeroDivisionError as e:
        print(f"{e}")
    else:
        print(f"{expression_str}={res}")
    finally:
        print("Calculation attempted")

safe_calculator("10*5")

# Q12. File Handling
# Write a program that:
# a) Creates a list of 5 employee dictionaries (name, department, salary) and saves them to employees.json
# b) Reads the JSON file back, then writes a CSV file employees.csv with headers
# c) Reads the CSV file and prints a summary: total employees, average salary, and the department with the highest total salary
# All file operations must use with statements and include error handling.

employees = [
    {"name": "John", "department": "IT", "salary": 50000},
    {"name": "Priya", "department": "HR", "salary": 60000},
    {"name": "Sarah", "department": "IT", "salary": 80000},
    {"name": "Amit", "department": "Finance", "salary": 55000},
    {"name": "Sarah", "department": "IT", "salary": 70000},
    {"name": "David", "department": "Sales", "salary": 45000}
]

with open("employee.json","w") as file:
    json.dump(employees,file,indent=4)

with open("employee.json","r") as file:
    data=json.load(file)

with open("employee.csv", "w", newline="") as file:
    writer = csv.DictWriter(file,fieldnames=data[0].keys())
    writer.writeheader()
    writer.writerows(data)

reader=[]
with open("employee.csv","r") as file:
    reader=list(csv.DictReader(file))
    # for emp in reader:
        

# c) Reads the CSV file and prints a summary: total employees, average salary, 
# and the department with the highest total salary

avgs=0
dept={}

for emp in reader:
    avgs+=int(emp["salary"])
    depts=emp["department"]
    sal=emp["salary"]
    if depts not in dept:
        dept[depts]=sal
    if sal>dept[depts]:
        dept[depts]=sal

summary={
    "total_employees":len(reader),
    "avg_salary":round(avgs/len(reader),2),
    "highest_salary_dept":max(dept,key=dept.get)
}

print(summary)


