def prime(n):
    if n<=1:
        return "not prime number"
    for i in range(2,n):
        if n%i==0:
            return "not prime"
    return "prime number"
n=int(input())
print(prime(n))  

#function code

def prime(n):
    cnt=0
    for i in range(1,n+1):
        if n%i==0:
           cnt+=1
    if cnt==2:
        return True
    else:
        return False
n=int(input())
print(prime(n))  


def prime(n):
    if n<1:
        return False
    sqrt=int(n**0.5)
    for i in range(2,sqrt+1):
        if n%i==0:
            return False
    return True
n=int(input())
print(prime(n))
