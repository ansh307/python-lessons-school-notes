print ("PROGRAM OF DIGIT SUM ")
n=input("Enter Any String ")
s=""
l=len(n)
a=range(0,l)
s2=0
s1=0
for i in a :
   if (n[i]==" "):
      s2=i

a=range(0,s2)
for i in a :
   if (n[i]==" "):
      s1=i
a=range(s2+1,l)
print (n[0],". ",n[s1+1],". ",n[s2+1:l])
print (n[0],n[s1+1:s2]," ",n[s2+1],".")
print (n[0:s1]," ",n[s1+1],". ",n[s2+1],".")
print (n[0],". ",n[s1+1],". ",n[s2+1],". ")
