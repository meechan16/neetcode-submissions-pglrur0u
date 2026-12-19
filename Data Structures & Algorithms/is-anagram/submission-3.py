class Solution:
    def isAnagram(self, s: str, t: str) -> bool:        
        x = len(s)
        if x != len(t):
            return False
        cnt = [0]*26
        for i in range(x):
            cnt[ord(s[i]) - 97] +=1
            cnt[ord(t[i]) - 97] -=1
        for i in cnt:
            if i !=0:
                return False
        return True

        
        