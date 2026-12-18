#problem 1
#plan of problem 1 : Print 1 to 10.
print("1st programme")

i = 1

while(i<11):
    print(i)
    i +=1

#problem 2 
#plan of problem 2 : Print 10 down to 1.
print("2nd programme")

a = 10

while(a>0):
    print(a)
    a -=1

#problem 3 
#plan for problem 3 : Sum of 1 to n. expected to test: 5 gives 15, 100 gives 5050.
print("3rd programme")

n = int(input("Enter n: "))
total = 0

for o in range(1, n + 1):
    total += o

print(total)
    
#problem 4
#plan of problem 4 : Multiplication table of n up to 10 (format 5 x 3 = 15).
print("4th programme")

number = int(input("ENTER THE NUMBER:"))

k = 1

while(k<11):
    print(number,"x",k,"=",number*k)
    k +=1

#problem 5 
#plan of problem 5: Ask for n and print its factorial.
#Test 5 gives 120, 0 gives 1, and a negative number should print a message.
print("programme 5th")

n_factorial = int(input("Enter n: "))

if n_factorial < 0:
    print("NEGATIVE VALUE IS INVALID!")

else:
    total_factorial = 1

    for l in range(1, n_factorial + 1):
        total_factorial *= l

    print(total_factorial)

#problem 6
#Count digits. Test: 12345 gives 5. What should 0 give?
print("programme 6th")

n_count = int(input("Enter value of n : "))
total_digits = 0

if(n_count==0):
    print("DIGIT COUNT:1")

else:
    n_count = abs(n_count)
    total_digits = 0
  
    while n_count > 0:
        n_count = n_count // 10
        total_digits += 1


print("DIGIT COUNT:",total_digits)


#problem 7
#plan of problem 7: 



























