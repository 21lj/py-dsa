class Solution:
    def isPalindrome(self, s: str) -> bool:
        # clean_str=''.join(x.lower() for x in s if x.isalnum())
        # return clean_str == clean_str[::-1]

        l, r = 0, len(s)-1
        while l < r:
            while l<r and not s[l].isalnum():
                l+=1
            while l<r and not s[r].isalnum():
                r-=1
            
            if s[l].lower() != s[r].lower():
                return False

            r-=1
            l+=1
        return True
    
# test = Solution()
# print(test.isPalindrome("A man, a plan, a canal: Panama"))