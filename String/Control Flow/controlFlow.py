#import time

age = int(input("Enter a number : "))

if(age<18):
  print("You are child, You cant vote")
elif(age >= 18 and age <= 45):
  print("You are Teenager, you can vote")
  if(age <= 25):
    print("You are a college student")
  else: 
    print("You are not student")
else:
  print("You are older, you can also vote")
  
# # Exercise 
# time = input("Enter a time with pm/am : ")

# if(time <= "7am"):
#   print("Good Morning")
# elif(time >= "12pm" and time <= "2pm"): 
#   print("Good Afternoon")
# else:
#   print("Good Evening!")
  
  
