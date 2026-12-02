from win_check import highest_card
from cards import * 
from player import * 
from computer import *



def play_turn(turn_number,player_score,computer_score):
    print(f"Hand {turn_number} of 10 | Score: You {player_score} - Computer {computer_score}")


# # def winner(player_have,player_hand,computer_have,computer_hand,player_score,computer_score ):
#     dict1= {"Quartet":6,"Full House":5,"Flash":4,"threesome":3,"Two pairs":2,"pair":1}
# #     if type(player_have)!= list  and type(computer_have)!= list:
# #         if dict1[player_have] > dict1[computer_have]:
# #             player_score+=1
# #             return player_score
# #         if dict1[player_have] < dict1[computer_have]:
# #             computer_score +=1 
# #             return computer_score

        
def winner(player_have,player_hand,computer_have,computer_hand):
    dict1= {"Quartet":6,"Full House":5,"Flash":4,"threesome":3,"Two pairs":2,"pair":1}
    if player_have and computer_have:
        if dict1[player_have] > dict1[computer_have]:
            return "Player"
        elif dict1[player_have] < dict1[computer_have]:
            return "Computer"
        else:
            return "Drow"
    elif player_have:
        return "Player"
    elif computer_have:
        return "Computer"
    else:
        return win_by_value(player_hand,computer_hand)

def win_by_value(player_hand,computer_hand):
    value,types = split_hand(player_hand)
    player_value= highest_card(value)
    value,types = split_hand(computer_hand)
    computer_value = highest_card(value)
    if computer_value > player_value:
        return "Computer"
    elif computer_value < player_value:
        return "Player"
    else:
        return "Drow"

def add_count(winner,game):
    if winner == "Player":
        game["player score"]+=1
    elif winner == "Computer":
        game["computer score"]+=1
    else:
        game["player score"]+=0.5
        game["computer score"]+=0.5

def main():
    turn_number = 1
    game={"player score":0,"computer score":0}
    while turn_number !=11:
        play_turn(turn_number,game["player score"],game["computer score"])
        cards = shuffle_cards(create_cards())
        player_have,player_hand = player(cards)
        computer_have,computer_hand = computer(cards)
        winner_name = winner(player_have,player_hand,computer_have,computer_hand)
        add_count(winner_name,game)
        turn_number+=1
        print(f"\n{winner_name} Won the round\n" if winner_name != "Drow" else f"\nIts a drow\n")












if __name__=="__main__":
    main()