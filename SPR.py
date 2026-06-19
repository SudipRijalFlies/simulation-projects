import random

# Initialize count dictionary
count = {}
moves = ["scissor","paper","rock"]
for a in moves:
    count[a] = {}
    for b in moves:
        count[a][b] = {}
        for c in moves:
            count[a][b][c] = {}
            for d in moves:
                count[a][b][c][d] = 0

def win_condition(user_input, ai_output):
    print("you chose", user_input.upper())
    print("and computer chose", ai_output.upper())
    if user_input == ai_output:
        print("The game was a draw.")
        return 0
    if user_input == "rock":
        if ai_output == "paper":
            print("you lost... AI predicted")
        else:
            print("you won. AI couldn't predict")
    if user_input == "paper":
        if ai_output == "scissor":
            print("you lost... AI predicted")
        else:
            print("you won. AI couldn't predict")
    if user_input == "scissor":
        if ai_output == "rock":
            print("you lost... AI predicted")
        else:
            print("you won. AI couldn't predict")

# Initial previous moves
prev_comp_move = "rock"
prev_user_move = "rock"
current_user_move = "rock"
predicted = "rock"
total_sample = 0

# Map input to moves
move_map = {"1":"rock", "R":"rock", "2":"paper", "P":"paper", "3":"scissor", "S":"scissor"}

while True:
    max_count = -1
    choice = input("Enter \nR or 1 for rock\nP or 2 for paper\nS or 3 for scissor\n'exit' to quit\n").strip().upper()
    
    if choice == "EXIT":
        break
    if choice not in move_map:
        print("Enter valid choice\n\n")
        continue

    # Convert input to move string
    current_user_move = move_map[choice]

    # AI prediction based on history
    for z in moves:
        if count[prev_user_move][prev_comp_move][current_user_move][z] > max_count:
            max_count = count[prev_user_move][prev_comp_move][current_user_move][z]
            predicted = z

    next_move = predicted  # AI move

    # Play round
    win_condition(current_user_move, next_move)

    # Update count dictionary
    count[prev_user_move][prev_comp_move][current_user_move][next_move] += 1

    # Update previous moves
    prev_comp_move = next_move
    prev_user_move = current_user_move
    total_sample += 1
