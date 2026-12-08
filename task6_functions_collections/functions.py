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
