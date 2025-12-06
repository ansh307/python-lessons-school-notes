front=-1
rear=-1
QUEUE=[]
cont=0
counter=-1
size=int(input("Enter Size of QUEUE "))
while True:
    while True:
        print "\n\n1. INSERT  "
        print "2. REMOVE   "
        print "3. SHOW  "
        print "4. EXIT  "
        ch=int(input("Enter Choice "))
        if ch>=1 and ch<=4:
            break
    if ch==1:
        if (rear==size-1):
            print "\nQUEUE IS NOW FULL \n  "
        else:
            counter=counter+1
            QUEUE.append(int(input("\nEnter No to Push ")))
            if (front==-1 and rear==-1):
               rear=0
               front=0
            else:
               rear=rear+1
    if ch==2:
        if (front==-1 and front==-1):
            print "\nQueue is  ALREADY EMPTY \n "
        else:
            print "Removed Element : ",QUEUE[0]
            QUEUE.pop(0)
            if (front==rear):
                rear=-1
                front=-1
            else:
                front=front+1
            counter=counter-1
    if ch==3:
        if (front==-1 and rear==-1):
            print "\n QUEUE is Empty \n"
        else:
            print "\n STATUS OF QUEUE \n"
            for i in range(0,counter+1):
                print QUEUE[i],
    if ch==4:
        cont=1;
    if cont==1:
        break;
