#flipping bits
def f1(n1,n2):
    flips=0
    while n1>0 or n2>0:
        t1=n1 & 1  #F
        t2=n2 & 1  #F
        if t1 != t2:
            flips +=1
        n1>>=1
        n2>>=1
    return flips
x=int(input("Enter number 1 : "))
y=int(input("Enter number 2 : "))
print("Number of flips needed : ",f1(x,y))

'''
1110 , 0010
1110 & 0001= 0=F
0010 & 0001= 0=F

111 & 001=001=T
001 & 001=001=T

11 & 01=01=T
00 & 01=0=F

1 & 1=T
0 & 1=F
'''