def longestPalindrome(s: str) -> str:
    # https://www.geeksforgeeks.org/problems/longest-palindrome-in-a-string3411/1
        # code here
    best = [0,0]
    local_best = [0,0]
    def expand(s,i,j):
        while i>=0 and j<len(s) and s[i]==s[j]:
            i-=1
            j+=1
        return (i+1,j)
    for i in range(len(s)):
        odd = expand(s,i,i)
        even = expand(s,i,i+1)
        if odd[1]-odd[0]<even[1]-even[0]:
            local_best = even
        else:
            local_best=odd
        if best[1]-best[0]<local_best[1]-local_best[0]:
            best = local_best
    # print(best)
    return s[best[0]:best[1]]
    
print(longestPalindrome("a"))