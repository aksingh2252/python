"""
PART 1: LIST – 10 QUESTIONS
---------------------------

Q1. Create a List
Create a list containing 10 numbers and print the list.
Example:
numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

Q2. Sum of List
Calculate the sum of all elements in a list.
Example:
numbers = [10, 20, 30, 40, 50]
Expected Output: 150

Q3. Find Maximum and Minimum
Find the largest and smallest numbers in a list.
Example:
numbers = [45, 12, 89, 23, 5, 67]
Expected Output:
Maximum: 89
Minimum: 5

Q4. Even and Odd Numbers
Separate and print all even and odd numbers from a list.
Example:
numbers = [10, 15, 20, 25, 30, 35, 40]

Q5. Remove Duplicates
Remove duplicate elements from a list.
Example:
numbers = [10, 20, 10, 30, 20, 40, 50, 30]
Expected Output: [10, 20, 30, 40, 50]

Q6. Reverse a List
Reverse a list without using the reverse() function.
Example:
numbers = [10, 20, 30, 40, 50]
Expected Output: [50, 40, 30, 20, 10]

Q7. Find Second Largest Number
Find the second largest number in a list.
Example:
numbers = [10, 50, 30, 90, 70, 80]
Expected Output: 80

Q8. Search an Element
Take a number as input from the user and check whether it exists in the list.
Example:
numbers = [10, 20, 30, 40, 50]
Input: 30
Expected Output: Element Found

Q9. Separate Positive and Negative Numbers
Store positive and negative numbers in separate lists.
Example:
numbers = [10, -5, 20, -10, 30, -15, 0]

Q10. Student Marks Analysis
Store 10 students' marks in a list and calculate:
- Total marks
- Average marks
- Highest marks
- Lowest marks
- Count of students scoring above 40
Example:
marks = [78, 45, 89, 32, 90, 56, 67, 38, 95, 72]



"""



print(" code start success full")
marks=[78, -5, 89, 32, 90, 56, 67, 380, 95, 72,20, 10, 30, 20, 40]



print("value store in a list ")
for i in marks:
    print (i, end=" ")




print (" Sum of value Store in a list")
total =0
for i in marks:
    total +=i
print(  "Total sum is = ",total )

# print ("Total Sum is ", sum(marks))


print("Find Maximum and Minimum")

max =marks[0]
min=marks[0]
for i  in marks:
    if i >= max:
        max=i
    if i <= min:
        min =i       

print("value is Maximum",max)
print("value is Minimum",min)

print("Even and Odd Numbers")
even=[]
odd=[]
for i in marks:
    if i %2==0:
        even.append(i)
    else:
        odd.append(i)

print("Even Numbers:", even)
print("Odd Numbers:", odd)


print("Remove Duplicates")
new_marks=[78, -5, 89, 32, 90, 56, 78, 380, 95, 32, 20, 10, 30, 20, 40]
unique=[]
for i in new_marks:
    if i not in unique:
        unique.append(i)

print(unique)


print ("Second largest ")

first=marks[0]
second=0

for i in marks:
    if  i > first:
        second = first
        first =i
    elif i > second and i !=first:
        second =i

print("First Largest:", first)
print("Second Largest:", second)

print("Search  an Element ")

search= 20

# for i  in marks:
#     if i == search:
#         print("Element found at index{index} =  ", i)


for index , i in enumerate(marks):
    if i==search:
        print(f"Element found at index {index} = {i}")


print("Positive and Negative Numbers")

Positive=[]
Negative=[]
for i in marks:
    if i >0:
        Positive.append(i)
    else:
        Negative.append(i)

print("Positive Numbers" ,Positive)
print("Negative Numbers" ,Negative)



Studend_marks = [78, 35, 89, 32, 90, 56, 67, 45, 95, 72, 20, 40, 100, 15, 60, 38, 85, 25, 40, 99]

"""- Total marks
- Average marks
- Highest marks
- Lowest marks
- Count of students scoring above 40"""

print ("Total Marks", sum(Studend_marks))
print("Average Marks ",sum(Studend_marks)/len(Studend_marks))

highest=Studend_marks[0]
for i in Studend_marks:
    if i > highest:
        highest=i
    
print("Highest marks is :",highest)

"""
PART 2: DICTIONARY – 10 QUESTIONS
---------------------------------

Q1. Create a Dictionary
Create a student dictionary containing name, age, course, and marks.
Example:
student = {
    "name": "Ankit",
    "age": 24,
    "course": "MCA",
    "marks": 85
}

Q2. Access Dictionary Values
Print the student's name and marks from the dictionary.
Example:
student = {
    "name": "Rahul",
    "marks": 90,
    "city": "Delhi"
}

Q3. Add New Keys
Add department and salary to an existing employee dictionary.
Example:
employee = {
    "name": "Ankit",
    "role": "AI Engineer"
}

Q4. Update Dictionary
Update the student's existing marks from 85 to 95.
Example:
student = {
    "name": "Rahul",
    "marks": 85
}

Q5. Delete a Key
Delete the age key from the dictionary.
Example:
student = {
    "name": "Ankit",
    "age": 24,
    "marks": 90
}

Q6. Find Maximum Value
Find which student has the highest marks and print their name and marks.
Example:
students = {
    "Rahul": 85,
    "Ankit": 95,
    "Amit": 78,
    "Priya": 92
}
Expected Output: Ankit: 95

Q7. Count Character Frequency
Count how many times each character appears in a string. You may ignore spaces.
Example:
text = "python programming"

Q8. Merge Two Dictionaries
Merge the following two dictionaries into one.
Example:
dict1 = {"name": "Ankit", "age": 24}
dict2 = {"city": "Bokaro", "role": "AI Engineer"}

Q9. Filter Dictionary
Print only the students whose marks are greater than 60.
Example:
students = {
    "Rahul": 45,
    "Ankit": 85,
    "Amit": 55,
    "Priya": 90
}

Q10. Employee Salary Analysis
Using the employee dictionary:
- Calculate total salary.
- Find the highest salary.
- Find the lowest salary.
- Print employees earning more than Rs. 30,000.
Example:
employees = {
    "Rahul": 25000,
    "Ankit": 40000,
    "Amit": 30000,
    "Priya": 45000,
    "Rohit": 20000
}


PRACTICE INSTRUCTIONS
---------------------
1. Try to solve each question yourself before looking for help.
2. First use basic Python concepts: loops, conditions, indexing, and built-in methods.
3. Test your code with different inputs.
4. Write your solution below each question or in a separate Python file.
5. Share your code for feedback and corrections.

Total: 20 Questions (10 List + 10 Dictionary)
"""