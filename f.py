#1) to check if user input numbers are equal or not (without using ==)
def f1(n1,n2):
    if((n1^n2)!=0):
        print(n1,"and",n2,"are not equal")
    else:
        print(n1,"and",n2,"are equal")

x=int(input("Enter number1 : "))
y=int(input("Enter number2 : "))
f1(x,y)