class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        # We need open and closed -> two variables which keeps track of how may open paranthesis we have added and how many close we have added
        # We can only add an open paranthesis if open < n
        # We can only add a closed paranthesis if it is < n and it is less than open. Because we cannot Add a closed paranthesis unless there is an open paranthesis is present to the left to make a valid combination
        # We reached a valid paranthesis if open and closed. == n
        stack = []
        res = []

        def dfs(open, close):
            if open == close == n:
                res.append("".join(stack))
            
            if open < n:
                stack.append("(")
                dfs(open + 1, close)
                stack.pop()
            
            if close < n and close < open:
                stack.append(")")
                dfs(open, close + 1)
                stack.pop()
        
        dfs(0, 0)
        return res