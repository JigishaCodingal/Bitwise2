#Two odd occuring
def f1(arr,size):
    x=arr[0]
    y=0
    z=0
    b=0

    for i in range(1,size):
        x=x^arr[i]
    b=x & ~(x-1)
    for i in range(size):
        if arr[i]&b:
            y=y^arr[i]
        else:
            z=z^arr[i]
    print("The two odd elements are : ",y,"and",z)
arr=[]
size=int(input("Enter array size : "))
for i in range(size):
    s=int(input("Enter arry element : "))
    arr.append(s)
f1(arr,size)