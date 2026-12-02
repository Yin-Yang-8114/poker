
from cards import create_cards,shuffle_cards,deel_card

card = shuffle_cards(create_cards())
# hand=[("H","2"),("S","8"),("H","2"),("H","8"),("H","2")]


def split_hand(hand):
    values= []
    types= []
    for value,type in hand:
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
    print(found)
    return found



# def frequency_check(hand):
#     found={}
#     for i in hand:
#         if i[1] not in found.keys():
#             found[i[1]]=[i]
#         else:
#             found[i[1]].append(i)
#     return found



def check_for(found:dict):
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



# def check_for(found:dict):
#     list1 = list(map(lambda l : len(l),found.values()))
#     if 4 in list1:
#         return "Quartet"
#     elif 3 in list1 and 2 in list1:
#         return "Full House"
#     elif 3 in list1:
#         return "threesome"
#     elif 2 == list(list1).count(2):
#         return "Two pairs"
#     elif 2 in list1:
#         return "pair"
#     else:
#         return None

def highest_card(values):
    values=sorted(values,reverse=True)
    return values


# print(check_for(frequency_check(hand)))

# print(win_check(hand))