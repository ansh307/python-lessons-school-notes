
# CREATING ARRAY

n=int(input("Enter Size of Array "))
arr=[]

# READING ARRAY

for i in range(n):
    arr.append(int(input("Enter No ")))

print (" ORIGINAL LIST ")

for i in range(len(arr)):
    print (arr[i]," ",end="")

for i in range(0,len(arr)-1):
    for j in range(i,len(arr)):
        if(arr[i]>arr[j]):
            t=arr[i]
            arr[i]=arr[j]
            arr[j]=t
print (" \n SORTED LIST \n ")

for i in range(len(arr)):
    print (arr[i]," ",end="")

