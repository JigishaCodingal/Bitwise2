def f1(n):
    if (n^1)==(n+1):#1001^0001=1000, 1001+1 =1010
        print(n,"is Even")
    else:
        print(n,"is Odd")
n=int(input("Enter a number : "))
f1(n)
