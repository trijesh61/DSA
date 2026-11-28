def perfect_number(n):
  l= []
  for i in range(1,n//2 +1):
    if n%i ==0:
      l.append(i)

  if sum(l) == n:
    return "Perfect Number"
  else:
    return "Not a Perfect Number"

print(perfect_number(28))