#Write a Python program to check whether a number is palindrome or not.

num = 202
org = num
rev =0
while num > 0:
    digit = num%10
    rev =rev*10+digit
    num= num//10


if rev ==org:
    print("True")
else:
    print("False")

