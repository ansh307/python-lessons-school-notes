print ("PROGRAM OF FINDING REVERSE OF A NUMBER ")
n=int(input("Enter Any No "))
s=0
while n>0 :
   r =  n % 10
   print ("r is ",r)
   s = s * 10 + r
   print ("s is ",s)
   n = int(n / 10)

print ("Reverse of number  = ",s)
