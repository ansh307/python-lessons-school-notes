def sum(a,b=0,c=0):
        z=a+b+c
        return z

a=int(input("Enter Any No "))
b=int(input("Enter Any No "))
c=int(input("Enter Any No "))
p=sum(a,b,c)
print ("Sum of Three nos  ",p)
q=sum(a,b)
print ("Sum of Two nos    ",q)
r=sum(a)
print ("Sum of One nos  ",r)
