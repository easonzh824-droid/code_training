def digital_sum(n):
    if n==0: 
        return 0
    else:
        return n+digital_sum (n-1)
def count_number(n):
    if n==0:
        return 
    else:
        print(n)
        count_number(n-1)
def number(n):
    if n==0:
        return 1
    else:
        return 2*number(n-1)
def factorial(n):
    if n==0:
        return 1
    else:
        return n*factorial(n-1)



print(digital_sum(10))
count_number(5)
print(number(5))
print(factorial(5))

