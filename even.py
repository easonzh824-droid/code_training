odd=[]
even=[]
def a(num):
    if num %2==1:
        odd.append(num)
    else:
        even.append(num)
for i in range(1,11):
    a(i)
print(f"偶數是{even},奇數是{odd}")
    
