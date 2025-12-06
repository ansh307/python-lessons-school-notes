print ("PROGRAM OF DIGIT SUM ")
n=int(input("Enter Any No "))
s=0
while n>0 :
   r =  n % 10
   s = s + r
   n = int(n / 10)
print ("Digit sum = ",s)
