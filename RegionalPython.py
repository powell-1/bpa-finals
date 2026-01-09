#Powell, Phoenix
player_amount = int(input("How many people are playing golf?: "))
#0 isnt valid so we tell the person to redo 
if player_amount <= 0:
    print("Less than 1 player- please restart and enter a valid number")
#what are player names
player_names = []
for i in range(player_amount):
    name = input(f"Enter person {i+1}'s name please: ")
#ensuring name is actually valid.
    if name == " ":
        print("name not possible- left blank or no real characters inputted. please try again by restarting.")
        while name == " ":
            player_amount -1
    elif name == "":
        print("name not possible- left blank or no real characters inputted. please try again by restarting.")
        while name == "":
            player_amount -1
#confirming that the name is added to the player list
    confirm = print(f"The name [{name}] has been saved to your list of players")
#adding to list
    player_names.append(name)
#checking if the number is equal to the eaarlier input amount of players, if it is, code will stop looping.
    if i == player_amount:
        break

print(f"Here is your list of players playing golf today: {player_names}")
hole_score = 9

for i in range(hole_score):
    player_scores_list = []
    score = list(input(f"What is {player_names[0]}'s score in hole {[i+1]}? "))
    player_scores_list.append(score)
    if i  == 9:
        break

print(f"{player_names[0]}'s scores, holes 1 through 9 are the following: [{player_scores_list}]")
