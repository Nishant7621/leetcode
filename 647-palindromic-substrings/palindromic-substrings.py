class Solution:
    def countSubstrings(self, s: str) -> int:
        n=len(s)
        res=[]
        for i in range(n):
            for j in range(i+1,n+1):
                res.append(s[i:j])
        count=0
        for i in res:
            if i==i[::-1]:
                count+=1
        return count

        