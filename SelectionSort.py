#select mins and swap
a=[6,4,9,2,5]
#size of array is n=5
n=len(a)

for i in range(n-1):
    min=i
    for j in range(i+1,n):
        if(a[j]<a[min]):
            min=j   #here assign index not the value cuz while swapping at the bottom we need to swap index not value
    temp=a[i]
    a[i]=a[min]
    a[min]=temp

print(a)

