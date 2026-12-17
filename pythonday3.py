#problem 1
#plan of problem 1: get a number and tell its positive , negative or zero....

NUMBER = int(input("ENTER THE NUMBER:"))

if(NUMBER>0):
    print("THE NUMBER IS POSITIVE")

elif(NUMBER==0):
    print("NUMBER IS ZERO NUTRAL")


else:
    print("THE NUMBER IS NEGATIVE")
        
#problem 2
#plan of problem 2: Get a number and tell its Number even or odd.
    
NUMBER2 = int(input("ENTER THE NUMBER:"))

if((NUMBER2+1)%2==0):
    print("THE NUMBER IS ODD NUMBER")

elif(NUMBER2==0):
    print("NUMBER IS EVEN NUMBER")

else:
    print("THE NUMBER IS EVEN NUMBER")

#problem 3
#Get age of user and tell user is eligible for vote or not in india.

age = int(input("ENTER THE age:"))

if(age>=18):
    print("YOU ARE ELIGIBLE FOR VOTE !")

elif(age==0):
    print("YOU ENTERED AGE IS NOT VALID")

elif(age<0):
    print("YOU ENTERED AGE IS NOT VALID")

else:
    print("YOU ARE NOT ELIGBLE FOR VOTE !")

#problem 4
#plan of problem 4:Get two numbers from user and print bigger number.

digit1 =int(input("ENTER FIRST NUMBER :"))
digit2 =int(input("ENTER SECOND NUMBER :"))

if(digit1>digit2):
    print("FIRST NUMBER IS BIGGER:",digit1)

elif(digit1==digit2):
    print("FIRST AND SECOND NUBER ARE EQUAL:",digit1,"=",digit2)

else:
    print("SECOND NUMBER IS BIGGER:",digit2)

#problem 5
#plan of problem 5:Get three numbers from user and print bigger number. 

first_number =int(input("ENTER FIRST NUMBER :"))
second_number =int(input("ENTER SECOND NUMBER :"))
third_number =int(input("ENTER THIRD NUMBER :"))

if first_number >= second_number and first_number >= third_number:
    largest = first_number
elif second_number >= third_number:
    largest = second_number
else:
    largest = third_number
print("The largest number is:", largest)

#problem 6
#plan of problem 6:Get marks from user and tell there grade.( A (90+), B (75+), C (60+), D (40+), F)

marks = int(input("ENTER YOUR MARKS:"))

if(marks>=90):
    print("GRADE:A")

elif(marks>=75):
    print("GRADE:B")

elif(marks>=60):
    print("GRADE:C")

elif(marks>=40):
    print("GRADE:D")    

else:
    print("GRADE:F","BETTER LUCK NEXT TIME")

#problem 7
#plan of problem 7:Test of year entered is leap year or not.

year = int(input("ENTER THE YEAR: "))

if year <= 0:
    print("THE ENTERED YEAR IS INVALID")
elif (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("THE YEAR ENTERED IS A LEAP YEAR")
else:
    print("THE YEAR ENTERED IS NOT A LEAP YEAR")

#problem 8
#plan of problem 8:Get username and password and if correct output 
#must show login succesful if wrong error or mismatch password

username = input("ENTER USER NAME :") #here i used username : nil 
password = input("ENTER YOUR PASSWORD:") #password 1234

if(username=="nil"and password=="1234"):
    print("LOGIN SUCCESSFUL")

else:
    print("USERNAME OR PASSWORD IS INCORRECT")

#problem 9 
#plan of problem 9: predictions of some question ......
#predict, then run True and False, not True, 5 > 3 or 2 > 8, 10 == 10.0, 
# a" == "A", and explain each in a comment.

# 1. Prediction: False
# Explanation: 'and' requires both sides to be True. Since one side is False, it returns False.
print(True and False)

# 2. Prediction: False
# Explanation: 'not' reverses the boolean value, turning True into False.
print(not True)

# 3. Prediction: True
# Explanation: 'or' returns True if at least one side is True. 5 > 3 is True, so the whole expression is True.
print(5 > 3 or 2 > 8)

# 4. Prediction: True
# Explanation: '==' checks if values are equal, regardless of data type (integer 10 equals float 10.0).
print(10 == 10.0)

# 5. Prediction: False
# Explanation: String comparison is case-sensitive. Lowercase "a" and uppercase "A" have different character codes.
print("a" == "A")

#problem 10:
#plan of problem 10: Exercise 10: break it on purpose (remove a colon, remove indentation,
#write if x = 5:) and write what each error means.

x = 10
if x > 5  # Missing colon here
    print("x is big")

