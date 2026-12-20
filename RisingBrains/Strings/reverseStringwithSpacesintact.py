# https://www.geeksforgeeks.org/problems/reverse-a-string-with-spaces-intact5213/1
def reverses(self, s):
    s=list(s)
    l=0
    r=len(s)-1
    while l<=r:
        if s[l]!=" " and s[r]!=" ":
            s[l],s[r]=s[r],s[l]
            l+=1
            r-=1
        elif s[l]==" ":
            l+=1
        else:
            r-=1
    return "".join(s)
