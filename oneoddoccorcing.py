def Oddoccuring(arr):
    res=0
    for element in arr:
        res=res^element
    return res
arr=[]
n=int(input("enter number of items you would like to have in your array"))
while(n):
    num=int(input("enter number"))
    arr.append(num)
    n-=1
print("Odd occuring number is : ",Oddoccuring(arr))

