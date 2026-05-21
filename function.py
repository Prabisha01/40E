def sum_number(a, b):
    return a + b

def sub_number(a, b):
    return a - b

def div_number(a, b):
    return a * b

def mult_number(a, b):
    return a *b 

sum = sum_number(3,54)
sub = sub_number(5, 6)
div = div_number(34, 65)
mul = mult_number(3,45)
print(f"{sum} {sub}{div}{mul}")

# use the default paramater for printing
#the name , age and marks of the student
#if marks is not given then it should be 40 by default
#print statement  Ram who is 36 has got 67 marks

def print_name(name, age =78, marks = 40):
    print(f"{name} who is {age} has git {marks} marks")
    
print_name("Ram", 5)
print_name("Ram", 5, 78 )


bank_balace = 1000

def deposit(amount):
    global bank_balace
    bank_balace = bank_balace + amount
    print(bank_balace)
    
def withdraw(amount):
    if(bank_balace < amount):
        print("Insufficient balance")
    else:
        print("succissifienct")
    
deposit(500)
withdraw(200)
withdraw(2000)


def calculator(operation):
    def compute(a, b):
        if operation == "add":
            return a +b 
        elif operation == "subtract":
            return a -b
        elif operation == "multiply":
            return a * b
        else:
            return "Inavlida"
        
    return compute

add = calculator("add")
print(add(7, 8))

def find_largest(*numbers):
    largest = numbers[0]
    for number in numbers:
        if number > largest:
            largest = number
    return largest
    
print(find_largest(3, 1, 9, 4, 7 ))


def introduce(greeting, *names):
    for name in names:
        print(f"{greeting} {name} ")
        
introduce("Hello", "Alice", "Bob", "Carol")

def create_profile(**info):
    for key , valuse in info.items():
        print(f"{key} {valuse}")
        
create_profile(name = "Alice", age= 34, city= "he", job = 734) 
    
def log(*args, **kwargs):
    print(args)
    for key , value in kwargs.items():
          print(f"{key} {value}")
          
log("ERROR", "File not found", code=404, file="data.txt")


sub1 = int(input("Enter marks for subject 1: "))
sub2 = int(input("Enter marks for subject 2: "))
sub3 = int(input("Enter marks for subject 3: "))
sub4 = int(input("Enter marks for subject 4: "))
sub5 = int(input("Enter marks for subject 5: "))

total = sub1 + sub2 + sub3 + sub4 + sub5
percentage = total / 5

print("Total marks:", total)
print("Percentage:", percentage)

if percentage >= 80:
    print("Grade: A")
elif percentage >= 60:
    print("Grade: B")
elif percentage >= 40:
    print("Grade: C")
else:
    print("Grade: Fail")
    
    
def calculate_area(length, breadth):
    area = length * breadth
    return area

length = int(input("Enter length: "))
breadth = int(input("Enter breadth: "))

result = calculate_area(length, breadth)
print("Area of rectangle:", result)


numbers = [12, 45, 23, 67, 34, 90, 11]

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("Largest number is:", largest)


students = {
    "Alice": 75,
    "Bob": 45,
    "Carol": 88,
    "David": 39,
    "Eve": 60
}

for name, marks in students.items():
    if marks > 50:
        print(name, "scored", marks)
        
numbers = [10, 15, 22, 33, 40, 51, 60]

even_count = 0
odd_count = 0

for num in numbers:
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print("Even numbers:", even_count)
print("Odd numbers:", odd_count)

numbers = (5, 10, 15, 20, 25)

total = 0

for num in numbers:
    total += num

print("Sum of tuple values:", total)


class_a = {"Alice", "Bob", "Carol", "David"}
class_b = {"Carol", "David", "Eve", "Frank"}

common_students = class_a & class_b

print("Students present in both classes:", common_students)


students = [
    {"name": "Alice", "age": 19},
    {"name": "Bob", "age": 17},
    {"name": "Carol", "age": 20},
    {"name": "David", "age": 16}
]

for student in students:
    if student["age"] > 18:
        print(student["name"])
        
        
numbers = (10, 20, 30, 20, 40, 10, 50)

unique_values = set(numbers)

print("Unique values:", unique_values)