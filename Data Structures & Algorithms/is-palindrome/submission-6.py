class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s)-1

        while right > left:
            while right > 0 and not s[right].isalnum():
                right -=1
            while left < len(s)-1 and not s[left].isalnum():
                left+=1
            if right < left: break
            if s[right].lower() != s[left].lower(): return False
            right -=1
            left +=1 
        return True