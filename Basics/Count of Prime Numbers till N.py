def prime_numbers_till_n(n):
  def prime_or_not(m):
    r =0
    for i in range(2,m//2 +1):
      if m%i == 0:
        return False 
    return True 

  c=0
  for i in range(2,n+1):
    if prime_or_not(i):
      c+=1

  return c 


print(prime_numbers_till_n(20))