print('FIND GRADE FROM MARKS  ')
a= int(input('ENTER FIRST SUBJECT MARKS '))
b = int(input('ENTER SECOND SUBJECT MARKS  ? '))
c = int(input('ENTER THIRD SUBJECT MARKS '))
d = int(input('ENTER THIRD SUBJECT MARKS '))
e = int(input('ENTER THIRD SUBJECT MARKS '))
s=a+b+c+d+e
pr=s/5;

if pr>=91 and pr<=100:
    grade="A1"
elif pr >=81 :
    grade="A2"
elif pr >=71 :
    grade="B1"
elif pr >=61 :
     grade="B2"
elif pr >=51 :
    grade="C1"
elif pr >=41 :
    grade="C2"
elif pr >=331 :
    grade="D"
elif  pr >=21 :
    grade="E1"
else:
    grade="E2"
print ("Total Marks = ",s," \n Grade = ",grade)




