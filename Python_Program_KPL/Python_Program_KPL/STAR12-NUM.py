print('PRINT STAR PROBLEM  ')
a= int(input('ENTER NUMBER OF LINES '))
k=0
for i in range(1,a+1):
    for j in range(1,i):
        k=k+1
        print (k,end="")
    print ()

