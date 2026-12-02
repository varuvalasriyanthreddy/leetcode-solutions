class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        ans=0
        for j in range(len(sentences)):
            s=sentences[j]
            temp=1
            for i in range(len(s)):
                val=s[i]
                if val==" ":
                    temp=temp+1
            ans=max(temp,ans)
            
        return ans


        