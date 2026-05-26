#Question1

def greet_user(name,role):
  if role=="admin":
    print(f"Welcome Admin {name}!")
  else:
    print(f"Hello {name}, enjoy your session.")

greet_user("Cial","admin")
greet_user("Jason","trainee")

#Question2

def register_student(name,course,country='South Africa'):
  print(f"Registration name: {name}  Course: {course}  Country: {country}")

register_student("Cial","Coding","South Africa")
register_student("Jamie","Digital Art")

#Question3
score1=int(input("Input 1st score: "))
score2=int(input("Input 2st score: "))
score3=int(input("Input 3st score: "))

def calculate_scores(score1,score2,score3):
  total=score1+score2+score3
  average=total/3
  return total, average 

total, average = calculate_scores(score1,score2,score3)

print(f"Total Score: {total}")
print(f"Average Score: {average:.2f}")

#Question4
name = input("Enter your name: ")
score4 = int(input("Enter 1st score: "))
score5 = int(input("Enter 2nd score: "))
score6 = int(input("Enter 3rd score: "))
def student_progress(name, score4, score5, score6):
    def average_score():
        return (score4 + score5 + score6) / 3
    avg = average_score()
    
    return f"{name}'s average score is: {avg:.2f}"

result=student_progress(name, score4,score5,score6)
print(result)

#Question5

def apply_to_list(list,function):
   result=[]
   for number in list:
      result.append(function(number))
   return result

numbers=[1,2,3,4]

double=apply_to_list(numbers, lambda x: x * 2)
print(f"Doubled list: {double}")

square=apply_to_list(numbers, lambda x: x ** 2)
print(f"Squared list: {square}")