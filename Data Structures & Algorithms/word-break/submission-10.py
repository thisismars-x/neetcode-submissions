class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:

        words = set(wordDict)

        from functools import cache

        @cache
        def _break(i: int) -> bool:
            if i == len(s):
                return True
            
            for word in words:
                if len(word) <= len(s) - i + 1:
                    if word == s[i:i+len(word)]:
                        if _break(i + len(word)):
                            return True

            return False

        return _break(0)