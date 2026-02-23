print(merge(a,b))
def merge(a,b):
    for i in range(len(a)):
        if a[i]>b[0]:
            a[i],b[0]=b[0],a[i]
            b.sort()
    return a+b
a=[1,3,5,7]
b=[2,4,6]
print(merge(a,b))
