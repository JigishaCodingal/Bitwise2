#divide two number without division operator
def divi(a,b):
    #divisor is positive or negative
    sign= (-1 if ((a<0)^(b<0)) else 1)
    #make divisor and dividend positive
    a=abs(a)
    b=abs(b)
    q=0
    temp=0
    for i in range(31,-1,-1):
        if (temp+(b<<i)<=a):
            temp += b<<i
            q |= 1<<i
    if sign == -1:
            q = -q
    return q
a=int(input("enter a :"))
b=int(input("enter b :"))
print("Result of division = ",divi(a,b))
