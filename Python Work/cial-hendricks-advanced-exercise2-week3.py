#Question1

a=5
a+=3
print(a)

b=10
b*=2
print(b)

c=7
c%=4
print(c)

import math
result = math.sqrt(a**2 + b**2 + c**2)
print(result)
print(round(result,2))

#Question2

x=int(input("Input a number:"))
y=int(input("Input a number:"))
z=int(input("Input a number:"))

is_even=(x % 2 ==0)
is_positive=(y > 0)
is_in_range=(10 <= z <= 50)

final_condition=(x%2==0) and (y>0) and (10<=z<=50)

print(final_condition)

#Question3

score=float(input("Enter your score:"))
bonus_points=5
late_penalty=10
raw_score=score+bonus_points-late_penalty

clamped_score=max(0, min(raw_score, 100))

if clamped_score>=90:
  grade="A"
elif clamped_score>=80:
  grade="B"
elif clamped_score>=70:
  grade="C"
elif clamped_score>=60:
  grade="D"
else:
  grade="F"

print(f"Your grade is:{grade}")

#Question4
num1=int(input("Input a number:"))
num2=int(input("Input a number:"))
operation=(input("Input an operation(+, -, *, /, %, **):"))

if operation=="+":
  result=num1+num2
elif operation=="-":
  result=num1-num2
elif operation=="*":
  result=num1*num2
elif operation=="**":
  result=num1**num2
elif operation=="/":
  if num2==0:
    result="ERROR: not allowed to divide by 0!"
  else:
    result=num1/num2
elif operation=="%":
  if num2==0:
    result="ERROR: not allowed to use 0!"
  else:
    result=num1%num2
else:
  result="Invaid operation chosen"

print(f"Results:{result}")