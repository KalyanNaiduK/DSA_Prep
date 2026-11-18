from collections import Counter
# leetCode 383

def canConstruct(ransome:str,magazine:str):
    
    c = Counter(magazine)
    
    for i in ransome:
        if i not in c:
            return False
        elif c[i]==1:
            del c[i]
        else:
            c[i]-=1
    
    return True

# Time O(n+m)
# Space  O(1)