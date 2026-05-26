#Question1

fruits=["Banana","Apple","Orange"]
print(fruits)

fruits.append("Watermelon")
print(fruits)

fruits.insert(0,"Grape")
print(fruits)

fruits.remove("Orange")
print(fruits)

print(f"Modified list: {fruits}")

#Question2

numbers=[1,2,3,4,5]
print(numbers)

squared_numbers=[number**2 for number in numbers]
print(f"squared: {squared_numbers}")

total_sum=sum(numbers)

average=total_sum/len(numbers)

print(f"Sum: {total_sum}")
print(f"Average: {average}")

#Question3

country_capital={
  "Egypt":"Cairo",
  "France":"Paris",
  "South Africa":"Bloemfontein"
}
print(country_capital)

country_capital.update({"Spain":"Madrid"})
print(country_capital)

country_capital["South Africa"]="Cape Town"
print(country_capital)

del country_capital["France"]
print(f"Modified list: {country_capital}")

#Question4

fruits_colors={
  "apple":"red",
  "naartjie":"orange",
  "banana":"yellow",
  "pear":"green"
}

keys=fruits_colors.keys()
print(keys)

values=fruits_colors.values()
print(values)

print(fruits_colors)

target_fruit=str(input("Input a fruit: "))

if target_fruit in fruits_colors:
  print(f"{target_fruit} is in the dictionary and it's color is {fruits_colors[target_fruit]}")
else:
  print(f"{target_fruit} is not in the dictionary.")