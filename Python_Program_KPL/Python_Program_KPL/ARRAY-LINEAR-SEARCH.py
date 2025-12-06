import sys
# CREATING ARRAY

n=int(input("Enter Size of Array "))
arr=[]

# READING ARRAY

for i in range(n):
    arr.append(int(input("Enter No ")))

print (" ORIGINAL LIST ")
for i in range(len(arr)):
    print (arr[i]," ",end="")

s=int(input("Enter No for Search "))
for i in range(0,n):
    if (s==arr[i]):
        print ("Search Successful at position ",i+1)
        sys.exit()
print ("Search Unsuccessful ")

