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
beg=0
end=n-1

while beg<end:
    mid = int((beg + end)/2)
    if (arr[mid]>s):
        end=mid-1
    elif(arr[mid]<s):
        beg=mid+1
    else:
        print ("Search Successful at position ",mid+1)
        sys.exit()
print ("Search Unsuccessful ")
