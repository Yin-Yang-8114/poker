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



# def check_for(found):
#     if 4 in found.values():
#         return "Quartet"
#     elif 3 and 2 in found.values():
#         return "Full House"
#     elif 3 in found.values():
#         return "threesome"
#     elif 2 and 2 in found.values():
#         return "Two pairs"
#     elif 2 in found.values():
#         return "pair"

# hand=[("H","1"),("S","2"),("H","4"),("H","4"),("H","2")]



# def check_index_to_replace(hand):
#     replace = []
#     values= [i[1] for i in hand]
#     for index,num in enumerate(values):
#         if values.count(num)==1:
#             replace.append(index)
#     return replace

# print(check_index_to_replace(hand))
# def add_to(i,x,y):
#     if i%2==0:
#         x+=1
#         return x
#     else:
#         y+=1
#         return y

def xzx():
    x = 0
    y =0 
    i=0
    while i != 10 :
        add_to(i,x,y)
        i+=1
    print(x)
    print(y)

xzx()
# print(hiilw(liat1))


a = [14,12,11,11,3]
b = [14,12,10,11,4]

print(a > b)
print(a < b )




score= [0,0]
score[1]-=1
print(score)