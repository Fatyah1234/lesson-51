def printTwoOdd(arr,size):
    xoro=arr[0]
    x=0
    y=0
    setbit=0
    for i in range(1,size):
       xoro=xoro^arr[i]
    setbit=xoro &~(xoro-1)
    for i in range(size):
        if(arr[i] & setbit):
            x=x^arr[i]
        else:
            y=y^arr[i]
    print("the two odd elements are",x,"&",y)
arr=[]
arr_size=int(input("enter size of array:"))
for i in range(0,arr_size):
    z=int(input("enter element:"))
    arr.append(z)
printTwoOdd(arr,arr_size)
