class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:

        st = ""

        for i in range(len(words)):
            st += words[i]

            if st == s:
                return True

            # if len(st) > len(s):
            #     return False

        return False