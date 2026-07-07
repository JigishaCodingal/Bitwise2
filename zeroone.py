#number of zeros and ones
def f1(n):#n=11001
    ones=0
    zeros=0
    while(n):
        if n&1==1:#11001 & 00001 = 00001, 01100 & 00001 =000,00110 & 00001 =0, 00011 & 00001=1,00001 & 00001=1
            ones += 1
        else:
            zeros += 1

        n = n>>1
    print("Ones :",ones,"Zeros",zeros)
num=int(input("Enter a number : "))
f1(num)