class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        ans=0
        for j in range(len(sentences)):
            k=sentences[j]
            temp=1
            for i in range(len(k)):
                  val=k[i]
                  if val==" ":
                      temp=temp+1
            ans=max(ans , temp)
        return ans
