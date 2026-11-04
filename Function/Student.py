# Create student class that takes name & marks of 3 subjects as arguments in constructor.Then create a method to print the average.


class Student:
    def __init__(Self,name,marks):
        Self.name = name
        Self.marks = marks


    def average(Self):
        sum=0
        for value in Self.marks:
            sum+=value
        print("Hi",Self.name,"Your Average Marks is :",sum/3)
    

std = Student("Ankit",[98,92,94])

std.average()