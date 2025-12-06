
a= int(input('ENTER FIRST NO '))
b= int(input('ENTER SECOND NO '))
c= int(input('ENTER THIRD NO '))
h=1
for i in range(1,a):
    if a%i==0 and b%i==0 and c%i==0:
        h=i
print "H C F = ",h

