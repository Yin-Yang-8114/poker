from cards import print_type,card_symbol,card_value

def print_hand(hand): # TODO the same for computer and mybe in the future for symbols 
    print(f"Your hand: {', '.join(f"[{i}]:{print_type(item[1],card_value)}{print_type(item[0],card_symbol)}"for i, item in enumerate(hand,1))}")