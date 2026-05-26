#Question1

x=int(input("Input a number:")) 
y=(x+3)
print(y)

z=(y*2)
print(z)

result=(x/y)
print(result)

#Question2

a=int(input("Input a number:"))
b=int(input("Input a number:"))
c=int(input("Input a number:"))
print(a>b)

if b % 2 ==0:
  print("b is even")
else:
  print("b is not even")

print(c<=a)

#Final_condition

condition1=a>b
condition2=b%2==0
condition3=c<=a

final_condition=(condition1) or (condition2 and condition3)
print(final_condition)

#Question3

score=float(input("Enter your score:")) 

if score>=90:
  grade="A"
elif score>=80:
  grade="B"
elif score>=70:
  grade="C"
elif score>=60:
  grade="D"
else:
  grade="F"

print(f"Your grade is:{grade}")

#Question4

num1=int(input("Input a number:"))
num2=int(input("Input a number:"))
operation=(input("Input an operation(+, -, *, /):"))

if operation=='+':
  result=num1+num2
elif operation=='-':
  result=num1-num2
elif operation=='*':
  result=num1*num2
elif operation=='/':
  if num2==0:
    result="ERROR: not allowed to divide by 0!"
  else:
    result=num1/num2
else:
    result="Invalid operation selected."

print(f"Results:{result}")