#x^y without mathematical functions
def f1(x,y):
    res=1
    while y>0:
        if y%2==0:
            x=x*x
            y = y>>1
        else:
            res=res*x
            y=y-1
    return res

a=int(input("Enter 1st number : "))
b=int(input("Enter 2nd number as power : "))
print("Answer is : ",f1(a,b))