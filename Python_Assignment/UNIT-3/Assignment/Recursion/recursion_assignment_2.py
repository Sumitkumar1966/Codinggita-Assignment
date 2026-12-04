# Q1
def even_digit_sum(n,position=0):
    if n==0:
        return 0
    digit=n%10
    if position%2==0:
        return digit+even_digit_sum(n//10,position+1)
    else:
        return even_digit_sum(n//10,position+1)
print(even_digit_sum(2345))
# Q2
 
