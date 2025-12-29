def sum_mul(n,m): #2 задача
    k = 0
    if n>0 and m> 0:
        for i in range(n,m,n):
            k = k + i
            print(i)
        return k 
            
    else:
        return 'INVALID'
    
def bonus_time(salary, bonus):
    if bonus == True:
        salary = salary * 10
        return salary
    else:
        return f'$  {salary}'
        
print(bonus_time(60000,False))
