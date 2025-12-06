print('PRINT STAR PROBLEM  ')
a= int(input('ENTER FIRST NO '))
b= int(input('ENTER SECOND NO '))
c= int(input('ENTER THIRD NO '))
h=1
for i in range(a,a*b*c+1):
    if i%a==0 and i%b==0 and i%c==0:
        break
print ("L C M = ",i)

