##dict
students = {
    "Name":"Anuj",
    "Age" :23,
    "Marks" :89,
}

students.update = {
    "Name" :"Ankit",
    "Age" :17,
    "Marks" :90,
}


del students["Ankit"]
for i in students:
    print(students)

students["Anuj"] = 90


