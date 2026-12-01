
from cards import create_cards,shuffle_cards,deel_card

card = shuffle_cards(create_cards())
# hand = deel_card(card,4)
hand=[("H","2"),("S","7"),("H","5"),("H","4"),("H","8")]


def split_hand(hand):
    values= []
    types= []
    for type,value in hand:
        types.append(type)
        values.append(value)
    return values,types




def win_check(hand):
    values,types = split_hand(hand)
    if flash(types):
        return "Flash"
    value_dict =frequency_check(values)
    rank = check_for(value_dict)
    if rank:
        return rank
    else:
        return highest_card(values)




def flash(types):
    if len(set(types))==1:
        return True
    return False

def frequency_check(values):
    found={}
    for i in values:
        if i not in found.keys():
            found[i]=1
        else:
            found[i]+=1
    return found


def check_for(found):
    if 4 in found.values():
        return "Quartet"
    elif 3 in found.values() and 2 in found.values():
        return "Full House"
    elif 3 in found.values():
        return "threesome"
    elif  list(found.values()).count(2)==2:
        return "Two pairs"
    elif 2 in found.values():
        return "pair"
    else:
        return None


def highest_card(values):
    return max(values)


