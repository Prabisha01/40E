#Take marks of 5 subjects from the user. Calculate the total, percentage, and grade.
# total=0
# for x in range(6):
#     marks=int(input("Enter marks" ))
#     if marks>80:
#         print("A")
#     else:
#         print("B")
#     total+=marks
    
# percentage=(total/5)
# print(f"Percentage is {percentage}")
# print(total)
    
#Write a program that asks the user to enter their name. 
# If the user enters nothing, print "Name cannot be empty". 
# name = input('Enter a name').strip()
# if len(name) == 0:
#     print('Name cannot be empty')
# else:
#     print(name)
    
#Write a function calculate_area(length, breadth) 
# that returns the area of a rectangle.
# Take length and breadth from the user and
# print the area. 
# length=int(input("enter length:"))
# breadth=int(input("enter breadth:"))
# def area(l,b):
#     _area=l*b
#     print(f"the area is {_area}")
# area(length,breadth)


#Create a list of numbers. 
# Find the largest number without 
# using the max() function. 

x=[1,2,3]
if x[1]<x[0]>x[2]:
 print(f"{x[0]}is greatest")
elif x[0]<x[1]>x[2]:
 print(f"{x[1]}is greatest")
else:
 print(f"{x[2]}is greatest")

    
    