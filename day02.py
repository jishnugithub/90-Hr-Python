# even or odd
a = int(input("Enter an integer: "))
print(a," is ",("Even" if (abs(a))%2 == 0 else "Odd"))

# largest of three (without max)
a = int(input("A: "))
b = int(input("B: "))
c = int(input("C: "))
print(a if (a >= b and a >= c) else (b if b >= c else c),"is greatest")

# leap year
y = int(input("Year: "))
print(y,"is",("a leap" if y%100 != 0 and y%4 == 0 or y%100 == 0 and y%400 == 0 else "not a leap"),"year")

# an elif chain differs from separate if statements.
a = 10
print("using if's")
if a > 9:
    print(a,"is 9+")
if a > 8:
    print(a,"is 8+")
if a > 7:
    print(a,"is 7+")
print("using elif/s")
if a > 9:
    print(a,"is 9+")
elif a > 8:
    print(a,"is 8+")
elif a > 7:
    print(a,"is 7+")

# sign of a munber
a = int(input("Enter a number: "))
print("Positive" if a > 0 else "Negative" if a < 0 else "Zero")

# grade calculator
m = int(input("Marks: "))
if 0 <= m <= 100:
    print("A grade" if m>=90 else "B grade" if m>=75 else "C grade" if m>=60 else "Fail")
else:
    print("Rejected")

# simple calculator
print("Enter A(operand)B in order accordingly")
a = int(input("A: "))
b = int(input("B: "))
o = input("Enter '+' or '−' or '*' or '/' : ")
match o:
    case '+':
        print("A+B =",a+b)
    case '-':
        print("A-B =",a-b)
    case '*':
        print("A*B =",a*b)
    case '/':
        print("A/B =",a/b)

# for, while loops
i = 1
for 1<= i <= 6:
    print(i)
    i+=1
j = 1
while j <= 6:
    print(j)
    j+=1