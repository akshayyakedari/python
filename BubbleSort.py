##Adjacent swaps
##time complexity=O(n^2)

# n=int(input("enter size of an array"))
# arr=[]

# for i in range(n):
#     num=int(input("enter array element"))
#     arr.append(num)

# print(arr)

a=[5,9,6,2,4]
#n=size of an array 
n=len(a)
for i in range(n-1):
    for j in range(n-1):
        if(a[j]>a[j+1]):
            temp=a[j]
            a[j]=a[j+1]
            a[j+1]=temp
       
print(a)
