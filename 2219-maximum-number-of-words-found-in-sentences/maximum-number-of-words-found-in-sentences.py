class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        def wordCount(arr):
            count=0
            for i in range(len(arr)):
                if arr[i]==' ':
                    count=count+1
            return count
        ar=[]
        for i in range(len(sentences)):
            ar.append(wordCount(sentences[i]))
        return max(ar)+1