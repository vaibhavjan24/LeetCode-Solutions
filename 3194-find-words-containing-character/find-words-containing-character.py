class Solution:
    def findWordsContaining(self, words: List[str], x: str) -> List[int]:
        def lCheck(word):
            for i in range(len(word)):
                if word[i]==x:
                    return True
            return False
        arr=[]
        for i in range(len(words)):
            if lCheck(words[i])==True:
                arr.append(i)
        return arr