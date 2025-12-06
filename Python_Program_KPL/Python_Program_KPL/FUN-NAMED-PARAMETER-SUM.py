def sum(principal=5000,rate=10,time=2):
        z=(principal*rate*time)/100
        return z

a=int(input("Enter Principal  "))
b=int(input("Enter Rate  "))
c=int(input("Enter Time  "))

q=sum(principal=a,time=c)
print ("Interest  OF PRINCIPAL AND TIME    ",q)
q=sum(time=c,rate=b)
print ("Interest  OF PRINCIPAL AND TIME    ",q)
q=sum(a,b,c)
print ("Interest  OF PRINCIPAL AND RATE AND TIME    ",q)
