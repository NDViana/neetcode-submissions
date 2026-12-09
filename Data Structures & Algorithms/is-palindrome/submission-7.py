class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s)-1

        while right > left:
            if not s[right].isalnum():
                right -=1
            elif not s[left].isalnum():
                left +=1
            elif right > left and s[right].lower() == s[left].lower():
                right-=1
                left+=1
            else:
                return False
                
        return True