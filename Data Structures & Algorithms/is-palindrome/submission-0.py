class Solution:
    def isPalindrome(self, s: str) -> bool:
        text = "".join(filter(str.isalnum, s)).lower()
        rev_text = text[::-1]
        
        if text == rev_text:
           return True
        else:
            return False