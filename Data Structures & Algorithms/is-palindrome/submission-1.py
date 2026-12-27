class Solution:
    def isPalindrome(self, s: str) -> bool:
        news = list(s)
        while len(news) > 1:
            if not news[0].isalnum():
                news.pop(0)
            elif not news[-1].isalnum():
                news.pop()
            elif news[0].lower() == news[-1].lower():
                news.pop()
                news.pop(0)
            else:
                return False
        return True