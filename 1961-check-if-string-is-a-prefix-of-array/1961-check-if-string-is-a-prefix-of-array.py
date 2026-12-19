class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        wor = ""

        for word in words:
            wor += word

            if wor == s:
                return True

            if len(wor) >= len(s):
                return False

        return False