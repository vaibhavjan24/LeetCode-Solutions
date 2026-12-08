class Solution:
    def firstPalindrome(self, words: list[str]) -> str:
        def palindrome(word):
            for i in range((len(word)//2)):
                if word[i]!=word[len(word)-i-1]:
                    return False
            return True
        i=0
        while i<len(words):
            if palindrome(words[i])==True:
                return words[i]
            else:
                i=i+1
        return ""