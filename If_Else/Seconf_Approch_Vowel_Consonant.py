#    Write a  program to input any alphabet and check whether it is vowel or consonant.
char = input("Enter the Alphabet = ")
#if num :"a" ,"e","i","o","u" or "A",'E',"I","O","U"
if len(char)==1 and char.isalpha():
    char= char.lower()

    
Vowel =["a" ,"e","i","o","u"]

if char in Vowel:
    print(f"{char} is alphabet ")
else:
    print(f"{char} is a consonant.")