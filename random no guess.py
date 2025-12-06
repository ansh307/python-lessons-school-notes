import random
num=random.randint(1,10)
user=-1
trycount=1
while num!=user:
    print("%d try : " % trycount,end="")
    user=int(input())
    if user<num:
        print("too less")
    elif user>num:
        print("too much")
    else:
        print("you guessed it!")
    trycount+=1