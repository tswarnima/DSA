class Solution:
    def resultingString(self, s: str) -> str:

        stack = []

        for ch in s:

            if len(stack) == 0:
                stack.append(ch)

            else:
                top = stack[-1]

                if abs(ord(ch) - ord(top)) == 1 or abs(ord(ch) - ord(top)) == 25:
                    stack.pop()

                else:
                    stack.append(ch)

        return "".join(stack)