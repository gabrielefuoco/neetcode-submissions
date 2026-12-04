class Solution:
    def isPalindrome(self, s: str) -> bool:
        pulita="".join(c.lower()for c in s if c.isalnum())
        for i in range(len(pulita)//2):
            if pulita[i]!=pulita[-(i+1)]:
                return False
        return True