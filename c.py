#to count bits in the number
#0110 : 3
def f1(n):
    count=0
    while n:
        count = count +1#1,2,3
        n=n>>1#11,1,0
    return count

num=int(input("Enter your number : "))
print("Total bits : ",f1(num))

