#Stdent report

# Step 1: Create employee.txt and write 3 employees

with open("employee.txt", "w") as file:
    file.write("Rahul\n")
    file.write("Priya\n")
    file.write("Rohan\n")

# Step 2: Read and print file content

print("Employees in file:")
with open("employee.txt", "r") as file:
    print(file.read())



with open("employee.txt", "a") as file:
    file.write("Rahul -85\n")
    file.write("Rohan-90\n")
    file.write("sneha-92\n")
    file.write("Amit-65\n")


print("After appending:")
with open("employee.txt", "r") as file:
    print(file.read())

# Step 5: Delete the file

import os

os.remove("employee.txt")
print("employee.txt deleted successfully.")