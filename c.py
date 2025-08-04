#program to check if a number is a power of 4
def f1(n):
    c=0
    if (n&(~(n&(n-1)))):
        while n>1:
            n=n>>1
            c+=1
    if c%2==0:
        return 1
    else:
        return 0
    