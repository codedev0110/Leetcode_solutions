class Solution:
    def longestValidParentheses(self, s: str) -> int:
        d = 0
        stack = []
        last_invalid = -1

        for i, ch in enumerate(s):
            if ch == '(':
                stack.append(i)
            else:
                if stack:
                    stack.pop()
                    if stack:
                        d = max(d, i - stack[-1])
                    else:
                        d = max(d, i - last_invalid)
                else:
                    last_invalid = i
        return d