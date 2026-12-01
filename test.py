# list1=[1,2,3,4,5]


# num1=["1","3","5","a","-1","8","1"]

# # for i in num1:
# #     list1.pop(i-1)
# #     print(list1)
# #     list1.insert(i-1,"a")
# #     print(list1)

# list2=[i for i in num1 if i.isdigit() and int(i)>0 and int(i)<6]
# list2 = list(set(list2))
# print(list2)



def check_for(found):
    if 4 in found.values():
        return "Quartet"
    elif 3 and 2 in found.values():
        return "Full House"
    elif 3 in found.values():
        return "threesome"
    elif 2 and 2 in found.values():
        return "Two pairs"
    elif 2 in found.values():
        return "pair"
