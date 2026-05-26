#Task1

def check_attendance(students,absentees):
  absent_list=[]
  for student in students:
    if student in absentees:
      absent_list.append(student)
  return absent_list

student_list=["Alice", "Bob", "Charlie", "David"]
absentee_list=["Bob","David"]

result=check_attendance(student_list,absentee_list)
print(result)

#Task2

def calculate_average_grade(student_grades):
  if not student_grades:
     return 0.0
  total_score=sum(student_grades.values())
  number_of_students=len(student_grades)
  average= total_score/number_of_students
  return average

class_grades={"Alice": 85, "Bob": 92, "Charlie": 78, "David": 90}
result=calculate_average_grade(class_grades)

print(f"The class average is: {result}")

#Task3

def operation_selector(operation):
  if operation=="Add":
    return lambda x,y:x+y
  elif operation=="Multiply":
    return lambda x,y:x*y
  else:
    return lambda x,y:None

add_function=operation_selector("Add")
result=add_function(4,6)
print(result)

multiply_function=operation_selector("Multiply")
results=multiply_function(3,7)
print(results)

#Task4

def calculate_trip_cost(distance,fuel_efficiency,fuel_price):
  liters=distance/fuel_efficiency
  total_cost=liters*fuel_price
  return total_cost

cost=calculate_trip_cost(200,10,2)
print(f"Total cost of trip was ${cost:.2f}")

grocery_inventory = {
    "Apples": 50,
    "Bananas": 30,
    "Tomatoes": 25,
    "Bread": 15,
    "Milk": 10
}

for item, quantity in grocery_inventory.items():
  print(f"Item: {item} has {quantity} items available.")

total_stock=sum(grocery_inventory.values())
print(f"Total stock available: {total_stock}")

#Task5

correct_pin="1234"
attempts=0

while attempts<3:
  user_pin=input("Input your PIN:")
  attempts+=1
  if user_pin==correct_pin:
   print("Access Granted.")
   break
  else:
    if attempts<3:
      print(f"Incorrect pin: Retry pin:{3-attempts}")
    else:
      print(f"Account locked.")

#Task6

import random

scores=[random.randint(0,100) for _ in range(10)]
print(f"Assignment Scores: {scores}")

total_score=0
for score in scores:
  total_score += score

average_score=total_score/len(scores)
print(f"Class average: {average_score:.2f}")

if average_score>75:
  print(f"Congfratulations! The class average is above 75!")
else:
  print(f"Keep up the good work!")

#Task7

participants = [
    "Alice", "Bob", "Charlie", "Diana", "Ethan", 
    "Fiona", "George", "Hannah", "Ian", "Julia", 
    "Kevin", "Laura", "Mason", "Nora", "Oscar", 
    "Paula", "Quinn", "Riley", "Sophia", "Thomas"
] #Taken off Google

random_selected=random.sample(participants,5)
print(random_selected)

#Task8+9

import fitness_tracker

try:
 dist_walk=float(input("Input the distance you walked(km): "))
 dist_ran=float(input("Input the distance you ran(km): "))
 dist_cycle=float(input("Input the distance you cycled(km): "))

 walk_cal_burnt = fitness_tracker.walk_calories(dist_walk)
 run_cal_burnt = fitness_tracker.run_calories(dist_ran)
 cycle_cal_burnt = fitness_tracker.walk_calories(dist_cycle)

 print(f"Calories burnt walking: {walk_cal_burnt:.2f}")
 print(f"Calories burnt running: {run_cal_burnt:.2f}")
 print(f"Calories burnt cycling: {cycle_cal_burnt:.2f}")

 total_cal = walk_cal_burnt + run_cal_burnt + cycle_cal_burnt
 print(f"The total calories burnt for the day: {total_cal:.2f}")
except ValueError:
  print("Please enter valid numbers for the distance. ")

#Task10

loan_amount=float(input("Input the total loan amount: "))
monthly_payment = float(input("Enter your monthly payment amount: "))

month=0
remaining_loan=loan_amount

while remaining_loan > 0:
    month += 1
    
    if remaining_loan < monthly_payment:
        monthly_payment = remaining_loan

    remaining_loan -= monthly_payment
    
    print(f"Month {month}: Paid ${monthly_payment:.2f}, Remaining loan: ${max(0, remaining_loan):.2f}")

print(f"Congratulations! You paid off the loan in {month} months.")