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