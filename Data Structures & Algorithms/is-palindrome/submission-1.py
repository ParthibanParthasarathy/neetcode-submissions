class Solution:
    def isPalindrome(self, s: str) -> bool:
        text = "".join(filter(str.isalnum, s)).lower()
        j = len(text)-1
        for c in text:
            if c != text[j]:
                return False
            j-=1
        return True

