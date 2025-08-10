""" NESTED LOOP
n1=int(input("enter the marks:"))
n2=int(input("enter the marks:"))
n3=int(input("enter the marks:"))
total=n1+n2+n3
average=total/3.0
print("total: ",total)
print("average:",average)
if n1>=35 and n2>=35 and n3>=35:
    print("Result : Pass")
    if average >= 98 and average<=100 :
        print("result A grade")
    elif average >=80 and average<=89:
        print("result B grade")
    elif average >=78 and average<=79:
        print("result C grade")
    else:
            print("print :D")
else:
    print("no grade")
"""
"""WHILE LOOP
i=1
while i<=10:
    print(i)
    i+=1
print("-----")
print("even no: ")
n=20
i=2
while i <=20:
    print(i)
    i += 2
    """

