# # # # import math
# # # # # # # # # # # print("Hello")

# # # # # # # # # # a = input("A : ")
# # # # # # # # # # b = input("B : ")
# # # # # # # # # # print("A+B = ",a+b)

# # # # # # # # # a = int(input("int A: "))
# # # # # # # # # b = int(input("int B: "))
# # # # # # # # # print("int(A+B)= ",a+b)

# # # # # # # # a = (input("A: "))
# # # # # # # # b = (input("B: "))
# # # # # # # # a1 = float(a)
# # # # # # # # b1 = float(b)
# # # # # # # # print("fl(A)=",a1)
# # # # # # # # print("fl(B)=",b1)
# # # # # # # # print("fl(A+B)=",a1+b1)

# # # # # # # p = int(input("principal: "))
# # # # # # # r = int(input("rate of interest: "))
# # # # # # # t = int(input("time(in years): "))
# # # # # # # print("Simple interest: ", p*r*t)

# # # # # # c = int(input("Celcius: "))
# # # # # # print("Fahrenheit: ",(c*1.8)+32)

# # # # # a1 = input("A1: ")
# # # # # b1 = input("B1: ")
# # # # # print("Strings: ",a1+b1)
# # # # # a2 = int(input("A2: "))
# # # # # b2 = int(input("B2: "))
# # # # # print("Numbers: ",a2+b2)

# # # # r = float(input("Radius: "))
# # # # p = math.pi
# # # # print("Circle Area: ",round(p*r*r,2))

# # # ml = list(map(int,input("Enter 5 subjects marks out of 100 with spaces: ").split()))
# # # ml_c = len(ml)
# # # ml_s = sum(ml)
# # # print("Total: ",ml_s)
# # # print("Percentage: ",((ml_s / (ml_c * 100)) * 100),"%")

# # def main():
# #     x = int(input("What's x? "))
# #     if is_even(x):
# #         print("Even")
# #     else:
# #         print("Odd")
# # def is_even(n):
# #     return True if n % 2 == 0 else False (also "return n%2 == 0" alone works)
# # main()

# name = input("What's your name? ")
# match name: 
#     case "Harry" | "Hermione" | "Ron":
#         print("Gryffindor")
#     case "Draco":
#         print("Slytherin")
#     case _:
#         print("Who?")

