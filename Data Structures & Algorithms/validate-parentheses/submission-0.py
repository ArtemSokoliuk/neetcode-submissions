class Solution:
    def isValid(self, s: str) -> bool:
        open_braces = {'(', '{', '['}
        braces = {')': '(', '}':'{', ']':'['}
        braces_left = []
        for i in s:
            if i in open_braces:
                braces_left.append(i)
            else:
                if not braces_left:
                    return False
                else:
                    if braces[i]==braces_left[-1]:
                        braces_left.pop()
                    else:
                        return False
        return not braces_left

