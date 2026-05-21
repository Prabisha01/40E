numbers = [3, 8, 15, 22, 7, 44, 6, 11, 19, 30]
evenCount = 0
oddCount = 0
for i in numbers:
    if(i %2 == 0):
        evenCount = evenCount +1
        
    else:
        oddCount = oddCount + 1

print(f"The oddcound is {oddCount}")
print(evenCount)


books = {
    "title" : "Mandala",
    "author": "Laxmi Prasad",
    "year": 46,
    "pages": 245
}
print(books.get('price', 'not available'))

student = {'name': 'Sam', 'grade': 8, 'score': 75}
student['score'] = 90
print(student)


classroom = {
   "student1": {"name": "Ram", "age": 90 , "marks": 87},
    "student2": {"name": "Ram", "age": 90 , "marks": 37},
     "student3": {"name": "Ram", "age": 90 , "marks": 87},
}
print(classroom)

for key, value in classroom.items():
    if(value["marks"] > 50):
        print("pass")
    else:
        print("fail")
        
#Question 3  
prices = {'apple': 50, 'banana': 20, 'mango': 80, 'grape': 120}
sumCount = 0
for key, value in prices.items():
    print(f"{key} cost Rs.{value} ")
    sumCount = sumCount + value
print(sumCount)
    
