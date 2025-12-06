def fact(n):
    f=1
    for i in range(2,n+1):
        f=f*i
    return f

a=int(input("Enter Any No "))
p=fact(a)
print ("Factorial Value of ",a, " = ",p)
