top=-1
arr=[]
cont=0

while True:
    while True:
        print ("\n\n1. PUSH  ")
        print ("2. POP   ")
        print ("3. SHOW  ")
        print ("4. EXIT  ")
        ch=int(input("Enter Choice "))
        if ch>=1 and ch<=4:
            break
    if ch==1:
        if (top==4):
            print ("\nStack Overflow\n  ")
        else:
            arr.append(int(input("\nEnter No to Push ")))
            top=top+1
    if ch==2:
        if (top==-1):
            print ("\nStack Underflow \n ")
        else:
            print ("Removed Element : ",arr[top])
            arr.pop(top)
            top=top-1
    if ch==3:
        if (top==-1):
            print ("\n Stack is Empty \n")
        else:
            print ("\n STATUS OF STACK \n")
            for i in range(0,top+1):
                print (arr[i],)
    if ch==4:
        cont=1;
    if cont==1:
        break;
