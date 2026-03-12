def candies(n, arr):
    # Write your code here
    candiesAmt = [1]*n
    
    for i in range(1,n):
        if arr[i]>arr[i-1]:
            candiesAmt[i]=candiesAmt[i-1]+1
            
    for i in range(n-2,-1,-1):
        if arr[i]>arr[i+1]:
            candiesAmt[i]=max(candiesAmt[i],candiesAmt[i+1]+1)
    
    total=sum(candiesAmt)
    return total
print(candies(6,[4,6,4,5,6,2]))

