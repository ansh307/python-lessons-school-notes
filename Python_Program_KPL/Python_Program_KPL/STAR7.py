print('PRINT STAR PROBLEM  ')
a= int(input('ENTER NUMBER OF LINES '))
for i in range(1,a+1):
    for j in range(1,a-i+1):
        print (" ",)
    for j in range(1,2*i):
        print ("*",end="")
    print ()
for i in range(a-1,0,-1):
    for j in range(1,a-i+1):
        print (" ",)
    for j in range(1,2*i):
        print ("*",end="")
    print ()
