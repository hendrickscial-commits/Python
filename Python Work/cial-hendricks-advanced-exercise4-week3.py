#Question1

dishes=["Vetkoek","Bunny Chow","Potjiekos","Chakalaka and Pap","Boerewors" ]
for i,dish in enumerate(dishes, start=1):
  print(f"Dish {i} : {dish}")

#Question2

import time

count=10
while count>0:
  print(count)
  time.sleep(1)
  count-=1

#Question3

print(f"{'Number':^6}{"Square":^6}{'Cube':^6}")

for i in range(1,11):
  square=i**2
  cube=i**3

  print(f"{i:^6}{square:^6}{cube:^6}")

#Question4

import random

color_list=["red","orange","yellow","green","pink","purple","black","white","grey","brown"]

random_selected=random.sample(color_list,5)
print(random_selected)

#Question5
import math_advanced

while True:
    print("\nSimple Calculator")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("q. Quit")

    choice = input("Enter choice (1-4/q): ")

    if choice == "q":
        print("Exiting calculator...")
        break

    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    if choice == "1":
        print("Result:", math_advanced.add(a, b))
    elif choice == "2":
        print("Result:", math_advanced.subtract(a, b))
    elif choice == "3":
        print("Result:", math_advanced.multiply(a, b))
    elif choice == "4":
        print("Result:", math_advanced.divide(a, b))
    else:
        print("Invalid choice, try again.")