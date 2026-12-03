class Solution:
    def scoreOfString(self, s: str) -> int:
        ans=0
        for i in range(len(s)-1):
            b=ord(s[i])
            a=ord(s[i+1])
            temp=abs(a-b)
            ans=ans+temp
        return ans