def listlength(a):
    if a == []:
        return 0
    else:
        return 1 + listlength(a[1:])
    
a = [1,2,3,4,5]
print("Length of list is : ", listlength(a))
