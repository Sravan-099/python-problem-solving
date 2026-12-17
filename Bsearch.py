nums= [1,2,3,4,5,6,7,8,9]
t = 8
l = 0
r = len(nums)-1
found = False
while l<=r:
    m = (l+r)//2
    if(nums[m]==t):
        print(m)
        found = True
        break
    elif(nums[m]<t):
        l = m+1
    else :
        r = m-1
if not found:
        print(-1)
        
