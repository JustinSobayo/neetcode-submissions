class Solution:
    def isValid(self, s: str) -> bool:
        """
        for every element in s i want to look for either an open parenthes and look in the hashmap and see if
        it is opened or closed
        the essense for this question is seeing if the parenthesis that we are on is in the map, then seeing if the one in the map is the one at the top of the stack, if it is at the top of the stack, then i would need to pop from the top of the stakc
        if the stack is empty then i return true at the end
        false otherwise
        s = {[]]}

        """

        valid = {
        ']' : '[',
        '}' : '{',
        ')' : '(',
        }
        stack = []
        for p in s:
            if p not in valid:
                stack.append(p)
            else:
                if stack and stack[-1] == valid[p]:
                    stack.pop()
                else:
                    return False
        print(stack)
        if not stack:
            return True
        else:
            return False