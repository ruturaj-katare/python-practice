#problem 1
x = str(input("enter your name :" ))
print("Hello",x)
#problem 2
a = int(input(" Enter first number :"))
b = int(input(" Enter second number :"))
print("addition", a+b)
print("subtraction", a-b)
print("product", a*b)
print("division", a/b)
#problem 3
y =int(input("Enter the number:"))
print("square of the number is :", y**2)
print("cube of the number is :", y**3)
#problem 4
z =int(input("Enter the radius of circle:"))
print("Area of the circle is :", 3.14*(z*z),"unit")
#problem 5
c =int(input("Enter the temprature in Celsius : "))
print("Temprature in Fahrenheit is :", (c* 9/5)+32,"F")
#problem 6 
t =int(input("Enter number of seconds: "))
k =(t//60)
l =(t%60)
print(k,"minutes",l,"sec")
#problem 7
n =int(input("enter a number:"))
o =(n%2)
p =(n%2==0)
print(o,p) #it gives 0 ,True for digit 4 its just the reminder 
#when four get divisible by 2 and other is just to chack the reminder is equal to 0 or not by comparison operators here is 0 so true
#it gives 1 ,True for digit 7 its just the reminder 
#when seven get divisible by 2 and other is just to chack the reminder is equal to 0 or not by comparison operators
#here in 7 the reminder comes out is 1 and its not equal to the zero so the output is false 
#problem 8
p_ =int(input("Enter principle:"))
r_ =float(input("Enter rate in %:"))
t_ =int(input("Enter time in years:"))
print("simple interest:",(p_ * r_ * t_) / 100,"rs")
#problem 9
d =(10)
e =(3)
print(d//e,",",d%e) #here the anser will be 3 and 1 because 3 fits 3 times in 10 and when 10 get divided by 3 the reminder will be 1.
d_ =(2)
e_ =(5)
print(d_**e_) #here the 2^5 in terms of our basic school maths answer will be 32.
d__ =(7)
e__ =(2)
print(d__/e__) #here the simple divion of 7 by 2 ans will be 3.5
print(d_+e *4) # here ans will be 14 because here 4 is multiplying the 3 and whern we add 2 it becomes 14.
print((d_+e) *4) #here 20 because of the bracket for the addition of 2 and 3 we multiple whole bracket after the addition .
#problem 10
'''age =input("Age :")
print(age+1)'''
#TypeError: can only concatenate str (not "int") to str
#correct meathod
age =int(input("Age :"))
print(age+1)

