def count_elements(arr):
  c=0
  for i in arr:
    if i%2!=0:
      c+=1
  return c