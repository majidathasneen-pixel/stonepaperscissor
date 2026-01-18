import random
#user input
user_choice=input("enter stone,paper,or scissor:").lower()
#valid options
options=["stone","paper","scissor"]
#check valid input
if user_choice not in options:
    print("Invalid choice!please enter  stone,paper,or scissor:")
else:#computer choice
    computer_choice=random.choice(options)
    print("user choice is",user_choice)
    print("computer choice is",computer_choice)
#decide winner
if user_choice==computer_choice:
    print("result=It's a draw")
elif(
        (user_choice=="stone" and computer_choice=="scissor" )or
    (user_choice=="scissor" and computer_choice=="paper")or(
        user_choice=="paper" and computer_choice=="stone" and
       computer_choice=="stone")
    ):
    print("result=you win")
else:
    print("result=computer win")
