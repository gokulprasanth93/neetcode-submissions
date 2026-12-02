class Solution:
    def isValid(self, s: str) -> bool:
        sign_bucket ={
            "}":"{",
            ")":"(",
            "]":"["
        }
        stack = []

        for i in s:
            if i in sign_bucket.values():
                stack.append(i)
            else:
                if not stack:
                    return False
                else:
                    pop_val = stack[-1]
                    compare_val = sign_bucket[i]
                    if pop_val != compare_val:
                        return False
                    else:
                        stack.pop()
        flag = False if len(stack)!=0 else True
        return flag

        