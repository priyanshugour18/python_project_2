#Q>1 Student Grade calculator
m1 = int(input("Enter your marks: "))
m2 = int(input("Enter your marks: "))
m3 = int(input("Enter your marks: "))
m4 = int(input("Enter your marks: "))
m5 = int(input("Enter your marks: "))

total = m1 + m2 + m3 + m4 + m5
per = total/5

if m1 < 33 or m2 < 33 or m3 < 33 or m4 < 33 or m5 < 33:
    print("fail")

elif per >= 90:
    print("Grade A+")

elif per >= 80:
    print("Grade A")

elif per >= 70:
    print("Grade B")

elif per >= 60:
    print("Grade C")

elif per >= 34:
    print("Grade D")

else:
     print("Fail")

print("percentage: ",per)
