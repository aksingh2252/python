student = {
    "name": "Ankit",
    "age": 24,
    "course": "MCA",
    "city": "Bokaro",
    "marks": [85, 90, 78, 95, 88],
    "subject":"python"
}
x = student["name"]
print(x)


# for key, value in student.items():
#     if key == "name" or key == "course" or key == "marks":
#         print(key, ":", value)



for i in student:
    if i == "name":
        print("Name:", student[i])

    elif i == "course":
        print("Course:", student[i])

    elif i == "marks":
        print("Marks:", student[i])

    elif i == "subject":
        print("subject",student[i])
        