class Solution(object):
    def removeKdigits(self, num, k):
        """
        :type num: str
        :type k: int
        :rtype: str
        """
        if len(num) == k:
            return "0"

        stack = []

        for i in range(len(num)):
            if not stack:
                stack.append(num[i])

            elif num[i] < stack[-1] and k > 0:
                while stack and num[i] < stack[-1] and k > 0:
                    stack.pop()
                    k -= 1
                stack.append(num[i])

            elif num[i] >= stack[-1] or k == 0:
                stack.append(num[i])

        while k > 0:
            stack.pop()
            k -= 1

        stri = ""
        for i in stack:
            stri += i

        stri = stri.lstrip('0')

        if stri == "":
            return "0"

        return stri