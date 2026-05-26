#Question1

fruits=["apple","banana","strawberry","pineapple","orange"]

for fruit in fruits:
  print(fruit)

#Question2

i=5

while i>=1:
  print(str(i))
  i=i-1

#Question3

for e in range(1,11):
  square=e*e
  print(square)

#Question4

import random

colors=["red","pink","blue","green","orange","yellow","purple"]

for x in range(3):
  print(random.choice(colors))

#Question5

import math_operations  

while True:
    print("\nSimple Calculator")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    choice = input("Enter choice (1-5): ")

    if choice == "5":
        print("Exiting calculator...")
        break

    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    if choice == "1":
        print("Result:", math_operations.add(a, b))
    elif choice == "2":
        print("Result:", math_operations.subtract(a, b))
    elif choice == "3":
        print("Result:", math_operations.multiply(a, b))
    elif choice == "4":
        print("Result:", math_operations.divide(a, b))
    else:
        print("Invalid choice, try again.")