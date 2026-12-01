from cards import * 



def player(cards):
    hand = deel_card(cards,5)
    replace = validate_replace_hand(hand)
    if replace:
        hand = replace_hand(hand,replace,cards)
        print_hand(hand)
    else:
        print("No cards to replace ")
        print_hand(hand)


def print_hand(hand): # TODO the same for computer and mybe in the future for symbols 
    print(f"Your hand: {', '.join(f"[{i}]:{print_type(item[1],card_value)}{print_type(item[0],card_symbol)}"for i, item in enumerate(hand,1))}")
 





def validate_replace_hand(hand):
    print_hand(hand)
    while True:
        user_choice = input("Replace up to 3 cards (Enter to keep all) ").strip().split()
        if user_choice:
            if len(user_choice)>3:
                print("Plese choose 3 numbers ONLY")
                continue
            list2=[i for i in user_choice if i.isdigit() and int(i)>0 and int(i)<6]
            if len(list2)< len(user_choice):
                print("Please enter only numbers btween 1-5")
                continue
            if len(list(set(user_choice))) < len(user_choice):
                print("Enter tree diffrent numbers")
                continue
            else:
                return list2
        else:
            return None


def replace_hand(hand:list,replace,cards):
    for i in replace:
        hand.pop(int(i)-1)
        hand.insert(int(i)-1,cards.pop(0))
    return hand


player(shuffle_cards(create_cards()))
