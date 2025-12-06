# A simple result maker application
print('                                         Welcome                 ')
print('-'* 100)
print("")
a=input("Enter student's name : ")
b=input("Enter " + a + " class : ")
print('-'* 100)
print("                                   Marks obtained by " + a+ "\n")
english=int(input("Marks in English        = " ))
maths=int(input("Marks in Maths          = "))
science=int(input("Marks in Science        = "))
social_science=int(input("Marks in Social Science = "))
hindi=int(input("Marks in Hindi          = "))
max_marks=int(input("enter the maxmarks of a any one subject  = "))
c=max_marks*5
print("")
total=int(english + maths + science + social_science +hindi)
print(a + " total martks = " + str(total))
percentage= (total/c) * 100

print(a + ' percentage= ' + str(percentage)+"%" )
print("")
print("Do you want to change any subject's marks?")
d=input('Reply with yes or no = ')
if d=="yes":
    e=input("Which subject: ")
    if e=="english":
        english=int(input("Marks in English        = " ))
    if e=="maths":
        maths = int(input("Marks in Maths          = "))
    if e=="science":
        science = int(input("Marks in Science        = "))
    if e=="social science":
        social_science = int(input("Marks in Social Science = "))
    if e=="hindi":
        hindi = int(input("Marks in Hindi          = "))
    total = int(english + maths + science + social_science + hindi)
    print(a + "total martks = " + str(total))
    percentage = (total / c) * 100

    print(a + ' percentage= ' + str(percentage) + "%")
    print("")

print("Thankyou! ")
print("&copy Krishna and Ansh 2019 ")




