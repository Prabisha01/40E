a = [1,2,3]
b = [1,2,3]
c = a
print(a is b)
print(a==b)
print(a is c)
print(id(a))
print(id(b))
print(id(c))
print(5 and 6)
print(5 or 6)
print("hi" and 0)
print("hi" or 0)
print(1 and 0)
print(1 or 0)
print("" and 0)
print("" or 0)


x = 56
y = 67.13
z= "Hello"
j = 2 + 3j
print(x)
print(type(x))
print(y)
print(type(y))
print(z)
print(type(z))
print(j)
print(type(j))

students = ["Ram", "Shyam", "Syham"]
print(students[-3])
print(students)
students[0] = "Hari"
print(students[0])

setsValue = {1,2,3,4,3}
print(setsValue)

studentsEnrolled = {
    "name" : "Prabisha",
    "age" : 123,
    "courses" : "msc in datascience",
    "subject" : ["Maths", "Science", "English"]
    
}
print(studentsEnrolled)
print(studentsEnrolled.keys())
print(studentsEnrolled["name"])
print(f"The name of the student is {studentsEnrolled['name']} , the age of the student {studentsEnrolled['age'] }, the course entrollerd is {studentsEnrolled['courses']}")

nameFortesting = "python"
print(nameFortesting.upper())
nameFortesting = nameFortesting.upper() #text changed to uppercase
print(nameFortesting)
print(nameFortesting.capitalize()) #all text changed tocapital
print(nameFortesting.casefold())
print(nameFortesting.center(80 , "*"))


marks = int(input("Enter the number"))

if(marks >= 80):
    print("Distinction")
elif(marks >= 60 ):
    print("First DIvisipn")
else:
    print("fail")
    
passwordSet = input("Enter the passwordSet")
passwordTyped = input("Enter the passwordTyped")
usernameSet = input("ENter the usernameSet")
usernameTyped = input("Enter the name")

if(usernameSet == usernameTyped and passwordSet == passwordTyped):
    print("Correct password and username")

elif (usernameSet != usernameTyped and passwordSet != passwordTyped):
    print("Incorrect password and username")

elif (usernameSet != usernameTyped):
    print("username")

else:
    print("password incorrect")
    
for i in range(6):
    print(i , end="")

num1 = int(input("Enter the number"))
for i in range(1, num1+6):
    print(i)
    
num2 = int(input("Enter the number"))
count = 0
if(num2 <=1):
    print("Not prime")
else:
    for i in range(1, num2+1):
        if(num2 % i == 0):
            count += 1
    
    if count == 2:
        print("prime")
    else:
        print("not prime")

for i in range(6):
    if i == 3:
       continue
    print(i)
    
    
for i in range(6):
    password = input("ENter the password")
    if(password == "1345"):
        print("found")
        break
    else:
        print("Not found")

for i in range(1, 10,2):
    print(i)
    
i = 1
while (i <= 5):
    print(i)
    i = i +1

while True:
    num1 = int(input("Enter the number"))
    if (num1 > 0):
        print("found")
        break
    else:
        print("Not found")


i = 0
while (i <=7):
    password = input("Enter the password")
    if (password  == "Hello"):
        print("found")
        break
    i = i+1
    #i +=1
else:
        print("Not found")
        
print(5 and 3)

for i in range(1, 6):
    if i == 3:
        break
    print(i)
    
marks = {"math": 80, "science": 90}

for subject in marks:
    print(subject)

try:  
    num1 = input("Enter the number")  
    num2 = input("Enter the number")
    div = int(num1)/int(num2)
    print(div)

except ZeroDivisionError as e:
    print(e)
    print("Cannot divide by 0")
except ValueError:
    print("The value to be integer")
except Exception as e:
    print(e)
else:
    print("hello the blocked run")
finally:
    print("program executed succesfully")
    

try:
    num = int(input("Enter a number: "))

except ValueError:
    print("Error Please enter a number.")

else:
    print("Success:", num)

finally:
    print("Program ended.")




lst = [10, 20, 30]
d = {'a': 1}

try:
    print(lst[5])
    print(d['z'])

except IndexError:
    print("List does not match")

except KeyError:
    print(" Dictionary key does n")



try:
    num = int(input("Enter a number: "))

    try:
        result = 100 / num
        print( result)

    except ZeroDivisionError:
        print("Cannot divide by zero.")

except ValueError:
    print("Please enter a valid number.")
    


    

#Take marks of 5 subjects from the user. Calculate the total, percentage, and grade.
