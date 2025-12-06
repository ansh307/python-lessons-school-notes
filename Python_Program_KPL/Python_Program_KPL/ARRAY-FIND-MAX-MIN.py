
# CREATING ARRAY

n=int(input("Enter Size of Array "))
arr=[]

# READING ARRAY

for i in range(n):
    arr.append(int(input("Enter No ")))

print (" ORIGINAL LIST ")

for i in range(len(arr)):
    print (arr[i]," ",end="")

l=arr[0]
for i in range(1,n):
    if (l<arr[i]):
        l=arr[i]

print ("\nLARGEST NO ",l)


l=arr[0]
for i in range(1,n):
    if (l>arr[i]):
        l=arr[i]

print ("SMALLEST NO ",l)

