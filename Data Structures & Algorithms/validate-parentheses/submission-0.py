class Solution:
    def isValid(self, s: str) -> bool:
        sym_dict = {')':'(', '}':'{', ']':'['}
        stack = []
        for c in s:
            if c in sym_dict: #for keys
                if not stack or stack[-1]!=sym_dict[c]:
                    return False

                stack.pop()

            else:
                stack.append(c)
        
        return not stack

        