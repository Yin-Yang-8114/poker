from cards import * 



def player(cards):
    hand = deel_card(cards,5)
    print(hand)
    print_hand(hand)

# print("Hand 1 of 10 | Score: You 0 - Computer 0")

def print_hand(hand): # TODO the same for computer and mybe in the future for symbols 
    print(f"Your hand: {', '.join(f"[{i}]:{print_type(item[1],card_value)}{print_type(item[0],card_symbol)}"for i, item in enumerate(hand,1))}")
 
player(shuffle_cards(create_cards()))



def play_turn():
    print(f"Hand {turn_number} of 10 | Score: You {player_score} - Computer {computer_score}")