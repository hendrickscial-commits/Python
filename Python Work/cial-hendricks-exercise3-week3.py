#Question1

def greet():
  print("Hello, world!")

greet()

#Question2

def personalized_greeting(name):
  print("Hello "+name+"!")

personalized_greeting("Cial")

#Question3

def square(number):
  return number ** 2
  
print(square(5))

#Question4

def rectangle_area(length,width):
  area=length*width
  print(area)

rectangle_area(4,7)

#Question5

def apply_operation(function, number):

  return function(number)


def double(number):

  return number * 2

print(apply_operation(double,7))

def square(number):

  return number ** 2

print(apply_operation(square, 3))

