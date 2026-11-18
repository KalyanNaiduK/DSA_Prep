# leetCode = 771

def numJewelsInStones(jewels:str,stones:str):
    s = set(jewels)
    count=0
    for i in jewels:
        if i in s:
           count+=1
    return count
# final - Time O(n+m) -> convertting the jewels from str to set gives O(1) lookup time , 
#               if it was checked on string i will be O(n) look up making the
#               over all time to O(n*m),
# Space O(N) 