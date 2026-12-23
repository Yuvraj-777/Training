i = 0
a = 0
b = 1
nums=[]
nums= [0, 1]
while(i<=10):
    i+=1
    res = a + b
    a = b
    b = res
    nums.append(res)
print("Fibonacci Series:", nums)