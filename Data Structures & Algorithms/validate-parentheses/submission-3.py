class Solution:
    def isValid(self, s: str) -> bool:
        dict={
            ")":"(",
            "}":"{",
            "]":"["
        }
        stack=[]
        for ch in s:
            if ch=="(" or ch=="{" or ch=="[":
                stack.append(ch)
            if ch==")" or ch=="}" or ch=="]":
                if not stack or dict[ch]!=stack[-1]:
                    return False
                stack.pop()
        return len(stack)==0

        