def print_board(top, middle, bottom):
    print(top)
    print(middle)
    print(bottom)

def check_end_game(top, middle, bottom, turn_counter):
        current_player = "X" if turn_counter % 2 != 0 else "O"
        top_across = str(len(set(top[1] + top[4] + top[7])))
        middle_across = str(len(set(middle[1] + middle[4] + middle[7])))
        bottom_across = str(len(set(bottom[1] + bottom[4] + bottom[7])))
        left_down = str(len(set(top[1] + middle[1] + bottom[1])))
        middle_down = str(len(set(top[4] + middle[4] + bottom[4])))
        right_down = str(len(set(top[7] + middle[7] + bottom[7])))
        left_diagonal = str(len(set(top[1] + middle[4] + bottom[7])))
        right_diagonal =  str(len(set(top[7] + middle[4] + bottom[1])))
        win = top_across + middle_across + bottom_across + left_down + middle_down + right_down + left_diagonal + right_diagonal
        if "1" in win:
            if (turn_counter - 1)  % 2 != 0:
                print("X Player wins!")
                return True
            else:
                print("O Player wins!")
                return True
        elif turn_counter == 10:
            return False
        else:
            print(current_player, f"Player, please choose the next square.")
            return False

def play_game(): 
    turn_counter = 1
    end_game = 0
    
    top = "[1][2][3]"
    middle = "[4][5][6]"
    bottom = "[7][8][9]"
    print("Welcome to Tic-Tac-Toe! X Player, please choose the first square. \n")
    print_board(top, middle, bottom)
    
    while end_game == 0:
        if turn_counter == 10:
            end_game += 1
            print("The game has ended in a stale mate.")
            continue
        else:
            pass
        selection = input("Which square would you like to choose? ")
        print("\n")
        if selection == "":
            print("Please choose a valid option 1-9.")
        elif selection in top:
            top = top.replace(selection, "X") if turn_counter % 2 != 0 else top.replace(selection, "O")
            turn_counter += 1
        elif selection in middle:
            middle = middle.replace(selection, "X") if turn_counter % 2 != 0 else middle.replace(selection, "O")
            turn_counter += 1
        elif selection in bottom:
            bottom = bottom.replace(selection, "X") if turn_counter % 2 != 0 else bottom.replace(selection, "O")
            turn_counter += 1
        else:
            print("Please choose an available square. 1-9")
            
        if check_end_game(top, middle, bottom, turn_counter):
            end_game += 1
            
        print_board(top, middle, bottom)

if __name__ == "__main__":
    play_game()

