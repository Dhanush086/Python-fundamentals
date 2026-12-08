#this is my first python prgogram
print("my python journey")
#Display a learning message
print("This is my first project")

#variables in python
name="Dhanush"
age=24
city="Hyderbad"
print(name)
print(age)
print(city)

#Data types in python
name="john"
age=28
height=5.8
is_learning=True
print(type(name))
print(type(age))
print(type(height))
print(type(is_learning))

#Type conversion
age="24" #intially a string
converted_age=int(age) #converted into an integer
print(converted_age)
print(type(converted_age))

#operators
a=10
b=3
print(a+b) #addition
print(a-b) #subtraction
print(a*b) #multiplication
print(a/b) #divsion
print(a//b) #floor divsion
print(a**b) #Exponentiation
print(a%b) #modulus

#comparison operators
salary=30000
print(salary>25000)
print(salary==30000)
print(salary<20000)

#logical operators
age=25
salary=30000
print(age>=18 and salary>=25000)
print(age>=18 or salary>=40000)
print(not age>=18)

#Assignment operators
salary=30000
salary+=5000
print(salary)

#input and output
name=input("Enter your name:")
age=int(input("enter your age:"))
height=float(input("enter you height in feet:"))
print("welcome",name)
print("Age",age)

#f-strings
name="Alex"
salary=30000
print(f"Employee {name} earns {salary} per month.")

#conditional statments and loops
age=21
if age>=18:
    print("eligible to vote")
else:
    print("not eligible")

#for loop
for number in range(1,11):
    print(number)

#while loop
n=10
count=1
while count<=n:
    print(count)
    count+=1

#break and continue
for number in range(1,11):
    if number==3:
        break  #break stop the loop completely
    print(number)
for number in range(1,11):
    if number==3:
        continue #continue skip the current iteration
    print(number)
#Nested loop
for i in range(1,10):
    for j in range(1,9):
        print(i,j)
#pass
for number in range(1,6):
    if number==3:
        pass
    print(number)

#function
def greet():
    print("Welcome to the company")
greet()
greet()

#function with parameters
def employee_details(name,department):
    print("Employee Name:",name)
    print("Department:",department)
employee_details("Alex","python Development")

#function with return value
def calculate_salary(basic_salary,bonus):
    total=basic_salary+bonus
    return total
result = calculate_salary(30000,5000)
print("Total salary:",result)
 #Defaut parameters
def employee_details(name,department="Python development"):
    print("Name:",name)
    print("Department:",department)
employee_details("Alex")
employee_details("John","Testing")
#python lists
employees=["Alex","john","sara"]
print(employees)
print(employees[0])#first item
print(employees[1])#second item

#add change and remove from list
departments=["Development","Testing","HR"]
#add an item
departments.append("support")
#changes an item
departments[1]="Quality Testing"
#remove an item
departments.remove("HR")
print(departments)

#tuples
departments=("Development","Testing","HR")
print(departments)
print(departments[0])
print(len(departments))

#sets
departments={"Development","Testing","HR","Testing"}
print(departments)

#dicitonaries
employee={"name":"Alex","id":101,"department":"Development"}
print(employee["name"])
print(employee["id"])
print(employee["department"])
