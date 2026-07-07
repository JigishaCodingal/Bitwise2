#One odd occuring number
def f1(arr):
    res=0
    for ele in arr:
        res=res^ele
    return res
arr=[]
n=int(input("Enter array size : "))

while(n):
    num=int(input("Enter a number : "))
    arr.append(num)
    n = n-1
print("\n \n Odd occuring number is : ",f1(arr))