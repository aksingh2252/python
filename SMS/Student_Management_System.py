import json
import os
student={}
File_name = "students.json"


def load_data():
    if os.path.exists(File_name):
        with open(File_name,"r") as f:
            return json.load(f)
    return{}


student = load_data()

def add_student():
    roll = input("Enter Roll Number = ")
    if roll in student:
        print("Roll Number is Already Exist.")
        return
    name= input("Enter the Full Name = ").strip().title()
    course=input("Enter the Course Name = ").strip().title()

    student[roll]={
        "name":name,
        "course":course,
        
    }

    print("Data successfully add ho gaya!")


def save_student():
    with open(File_name,"w") as f:
        json.dump(student,f , indent=4)






add_student()
save_student()