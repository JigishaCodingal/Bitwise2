#rightmost set bit
def f1(n):#11001
    c=0
    while(n):
        c=c+1
        if n&1==1:
            break
        n = n>>1
        
    print("rightmost set bit is at position :",c)
num=int(input("Enter a number : "))
f1(num)