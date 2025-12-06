
# CREATING ARRAY

n=int(input("Enter Size of Array "))
arr=[]

# READING ARRAY

for i in range(n):
    arr.append(int(input("Enter No ")))

# FIRST STYLE

for i in range(len(arr)):
    print (arr[i])

# SECOND STYLE WITHOUT LOOP SEPARATED BY SPACE

print (arr)

# THIRD STYLE WITHOUT LOOP WITH USING STRING

print (str(arr)[1:-1])

