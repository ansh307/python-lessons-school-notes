print('PRINT STAR PROBLEM  ')
a= int(input('ENTER NUMBER OF LINES '))
for i in range(1,a+1):
    for j in range(1,i):
        print (chr(64+j),end=""),
    print ()

