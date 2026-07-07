#one odd occuring
n=int(input("How many elements in the array? "))#7
ar=[]
i=1
while i<=n:#fill array, i<=7
    x=int(input('Enter a number : '))
    ar.append(x)
    i+=1
res=0
for x in ar:# x will take each number from array one by one
    res=res^x
print(res,"is odd occuring number in array",ar)

