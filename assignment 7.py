num1=[1,2,3,4,5,6,8,9,4,7,6]
d=[]
for num in num1:
    if num1.count(num)>1 and num not in d:
        d.append(num)
print("dup element:",d)
    
