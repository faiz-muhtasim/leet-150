ratings = [1,0,2]
cmax = 1
res = 0

if len(ratings) == 1:
  print(1)
elif len(ratings) ==2:
  if ratings[0] == ratings[1]:
    print(2)
  else:
    print(3)
else:
  
  if ratings[0] <= ratings[1]:
    cmax = 1
    res += cmax
  else:
    cmax += 1
    res += cmax

  if ratings[-1] <= ratings[-2]:
    cmax = 1
    res += cmax
  else:
    cmax += 1
    res += cmax


  for i in range(1, len(ratings)-1):
    if ratings[i-1] < ratings[i] > ratings[i+1]: #duitar thekei boro
      cmax += 1
      res += cmax
    elif ratings[i-1] > ratings[i] < ratings[i+1]: #duitar thekei choto
      cmax = 1
      res += cmax
    elif ratings[i-1] < ratings[i] < ratings[i+1]: #aager ta theke boro, porer ta theke choto
      cmax += 1
      res += cmax
    elif ratings[i-1] > ratings[i] > ratings[i+1]: #aager ta theke choto, porer ta theke boro
      res += 2
    elif ratings[i-1] == ratings[i] > ratings[i+1]: #aager tar shoman, porer ta theke boro
      res += cmax
    elif ratings[i-1] < ratings[i] == ratings[i+1]: # aager ta theke boro, porer tar shoman
      cmax += 1
      res += cmax
    elif ratings[i-1] == ratings[i] < ratings[i+1]: # aager tar shoman, porer tar theke choto
      cmax = 1
      res += cmax
    elif ratings[i-1] > ratings[i] == ratings[i+1]: #aager ta theke choto, porer tar shoman
      cmax = 1
      res += cmax
    elif ratings[i-1] == ratings[i] == ratings[i+1]: # duitar shoman
      cmax = 1
      res += cmax

  print(res)
