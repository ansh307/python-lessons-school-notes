print ("Reverse of a string and checking of palindrome")
n=input("Enter Any String ")
s=""
l=len(n)
a=range(l-1,-1,-1)
for i in a:
   s = s + n[i]
print ("Reverse of String ", s)

if (n==s):
   print (n, " is Palindrom ")
else :
   print (n, " is Not Palindrom ")


