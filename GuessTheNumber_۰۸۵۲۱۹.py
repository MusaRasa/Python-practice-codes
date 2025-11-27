import random as rn
score = 0
pc_choice = rn.randint(0, 10)
while True:

   try:
       usser_choice = int(input("Enter a number between 0 and 10: "))
   except ValueError:
       print("Please enter a number between 0 and 10 ")
       continue
   if usser_choice < pc_choice:
       print("Your choice is less than personal computer choice ")
   elif usser_choice > pc_choice:
       print("Your choice is greater than personal computer choice ")
   else:
       score += 1
       print(f"It is correct! \nYour score is: {score} ")
       if score == 3:
           print("You won! ")
           break
       pc_choice = rn.randint(0, 10)
       print("New number, try to guess again. ")
