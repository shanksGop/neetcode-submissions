class Solution:
    def isPalindrome(self, s: str) -> bool:
        news = list(s)
        left=0
        right = 0
        while (len(news)-right-1)>(left):
            if not news[left].isalnum():
                left += 1
            elif not news[len(news)-right -1].isalnum():
                right +=1
            elif news[left].lower() == news[len(news)-right-1].lower():
                left +=1
                right+=1
            else:
                return False
        return True