"""Task 5: Course Pricing Logic Based on User Role (if-elif-else)
Problem Statement: PW Skills offers different prices for different users:

"Student": ₹499
"Professional": ₹999
"Institution": ₹4999
Take user role as input and print the course price accordingly. If an unknown role is entered, print "Invalid user role"."""


course= "PW data Analytic"
role= input("Enter the role:")

if role == 'Student':
    print ("Course Fee is 499")
elif role =="Professional":
    print("Course Fee is 999")
elif role == "Institution":
    print("Course Fee is 4999")
else:
    print("Invalid user role")
