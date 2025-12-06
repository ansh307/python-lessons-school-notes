print ("PROGRAM OF NUMBER PALINDROME ")
n=int(input("Enter Any No "))
s=0
k=n;
while n>0 :
   r =  n % 10
   s = s * 10 + r
   n = int(n / 10)
if (k==s) :
    print (k , " Is Palinddrom ")
else :
    print (k , "Is Not Palindrom ")
