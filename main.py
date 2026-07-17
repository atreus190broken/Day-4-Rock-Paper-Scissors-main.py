import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

Game_list = [rock, paper, scissors]

print("let's play rock , paper , scissors")
player_choice = int(input("choose 0 for rock ,1 for paper ,2 for scissors :\n"))
computer_choice = random.randint(0,2)

if player_choice in [0 , 1 , 2]:
    print("ur choice:\n\n",Game_list[player_choice])
    print("computer's choice:\n\n",Game_list[computer_choice])

if player_choice == computer_choice:
    print("it's a tie")
elif player_choice == 0:
    if computer_choice == 1:
        print("u lose")
    else:
        print("u win")
elif player_choice == 1:
    if computer_choice == 0:
        print("u win")
    else:
        print("u lose")
elif player_choice == 2:
    if computer_choice == 0:
        print("u lose")
    else:
        print("u win")
else:
    print("WRONG input")







