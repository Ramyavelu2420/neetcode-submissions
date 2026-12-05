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
                if not stack:
                    return False
                if dict[ch]!=stack.pop():
                    return False
        return not stack

        