x=int(input("enter a number"))

i=1
n=[]
divisors=0
while i**2<=x:
    if(x%i==0):
        n.extend([i])
        if(x/i!=i):
            n.append(x//i) #for avoiding dec values use x//i
    i=i+1

n.sort()
print(n)

for j in n:
    divisors+=1
print("The number of divisors of",x,"are",divisors)