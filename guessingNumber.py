import random

com = random.randint(1,100);
score = 0

while(True):
  score += 1
  user = int(input("Enter a number from 1 - 100:- "))

  if(com == user):
    print(f"Hurraahh!! you guess it right {score} score")
  elif(user > com):
    print("Sorry guess a litle lower")
  elif(user < com):
    print("Sorry guess a litle higher")
