def binary_search(a,target,left,right):
  mid = (left+right)//2
  if left > right:
    return -1
  if a[mid]==target:
    return mid 
  elif a[mid] < target:
    left = mid+1
    return binary_search(a,target,left,right)
  else:
    right = mid - 1
    return binary_search(a,target,left,right)





a = [10, 20, 30, 40, 50, 60, 70]

target = 50

result = binary_search(a, target, 0, len(a)-1)

print(result)
